from __future__ import annotations

import json
import time
from typing import Any, Mapping, Optional
from urllib.parse import quote

import httpx

from ._errors import SecuveriApiError, SecuveriSignatureError
from ._verify import Body, DEFAULT_TOLERANCE_SECONDS
from ._verify import verify_result as _verify_result
from ._verify import verify_webhook as _verify_webhook
from ._verify import verify_webhook_jws as _verify_webhook_jws
from ._version import __version__
from .openapi.client import AuthenticatedClient

DEFAULT_BASE_URL = "https://api-verify.secuveri.com"

_UNSET: Any = object()


class Secuveri:
    """Client for the secuveri API.

    >>> from secuveri import Secuveri
    >>> client = Secuveri(api_key="sk_test_...")

    The helpers on this class return the API's JSON as plain dicts. Every
    endpoint in the OpenAPI description is also available, with typed models,
    through `client.api` and the modules in `secuveri.openapi.api.default`.
    """

    def __init__(
        self,
        api_key: str,
        *,
        base_url: Optional[str] = None,
        organization_id: Optional[str] = None,
        timeout: float = 30.0,
        jwks_cache_seconds: float = 300.0,
        transport: Optional[httpx.BaseTransport] = None,
    ) -> None:
        """
        Args:
            api_key: An organization API key: `sk_test_...` (sandbox) or
                `sk_live_...`. Keep it on your server.
            base_url: Defaults to https://api-verify.secuveri.com.
            organization_id: Your organization id (Settings). When set,
                `get_result` also checks that a result was issued to you.
            timeout: Seconds per request.
            jwks_cache_seconds: How long the published signing keys are cached.
            transport: A custom httpx transport, for example
                `httpx.MockTransport` in tests.
        """
        if not api_key:
            raise ValueError("secuveri: an API key is required")
        self._api_key = api_key
        self.base_url = (base_url or DEFAULT_BASE_URL).rstrip("/")
        self.organization_id = organization_id or None
        self._jwks_cache_seconds = jwks_cache_seconds
        self._jwks: Optional[dict[str, Any]] = None
        self._jwks_at = 0.0
        httpx_args: dict[str, Any] = {}
        if transport is not None:
            httpx_args["transport"] = transport
        self.api = AuthenticatedClient(
            base_url=self.base_url,
            token=api_key,
            prefix="",
            auth_header_name="x-api-key",
            headers={"user-agent": f"secuveri-python/{__version__}", "accept": "application/json"},
            timeout=httpx.Timeout(timeout),
            httpx_args=httpx_args,
        )

    @property
    def sandbox(self) -> bool:
        """True for an `sk_test_` key: sessions run sandbox workflows."""
        return self._api_key.startswith("sk_test_")

    def close(self) -> None:
        self.api.get_httpx_client().close()

    def __enter__(self) -> Secuveri:
        return self

    def __exit__(self, *exc_info: Any) -> None:
        self.close()

    def request(
        self,
        method: str,
        path: str,
        *,
        json_body: Any = None,
        params: Optional[Mapping[str, Any]] = None,
        headers: Optional[Mapping[str, str]] = None,
    ) -> Any:
        """Calls any endpoint and returns the parsed JSON. Raises SecuveriApiError on a non-2xx answer."""
        request_headers = dict(headers or {})
        content: Optional[bytes] = None
        if json_body is not None:
            request_headers["content-type"] = "application/json"
            content = json.dumps(json_body).encode("utf-8")
        query = {key: value for key, value in (params or {}).items() if value is not None}
        response = self.api.get_httpx_client().request(
            method, path, content=content, params=query, headers=request_headers
        )
        body: Any = None
        if response.content:
            try:
                body = response.json()
            except ValueError:
                body = None
        if response.is_error:
            error = body if isinstance(body, dict) else {}
            message = error.get("message")
            code = error.get("code")
            raise SecuveriApiError(
                response.status_code,
                message if isinstance(message, str) else f"secuveri API answered {response.status_code}",
                code if isinstance(code, str) else None,
            )
        return body

    def create_session(self, *, idempotency_key: Optional[str] = None, **fields: Any) -> dict[str, Any]:
        """POST /v1/sessions.

        Pass the body fields as keyword arguments: `workflow_id`, `vendor_data`,
        `metadata`, `callback_url`, `language`, `contact`, `send_link`,
        `expected_details`, `sandbox_scenario`, `type`, `reusable`. With
        `idempotency_key`, a retry with the same key and body within 24 hours
        returns the first session without a second charge.
        """
        headers = {"idempotency-key": idempotency_key} if idempotency_key else None
        return self.request("POST", "/v1/sessions", json_body=fields, headers=headers)

    def jwks(self, refresh: bool = False) -> dict[str, Any]:
        """The published signing keys (/.well-known/jwks.json), cached; `refresh` fetches them again."""
        now = time.monotonic()
        if not refresh and self._jwks is not None and now - self._jwks_at < self._jwks_cache_seconds:
            return self._jwks
        response = self.api.get_httpx_client().get("/.well-known/jwks.json")
        if response.is_error:
            raise SecuveriApiError(response.status_code, "Could not fetch the JWKS")
        self._jwks = response.json()
        self._jwks_at = now
        return self._jwks

    def verify_result(self, jws: str, organization_id: Optional[str] = _UNSET) -> dict[str, Any]:
        """Verifies a signed result against the published keys.

        Fetches the keys again once when the key id is unknown (during a key
        change both keys are listed). Uses the client's `organization_id`
        unless you pass one.
        """
        audience = self.organization_id if organization_id is _UNSET else organization_id
        try:
            return _verify_result(jws, jwks=self.jwks(), organization_id=audience)
        except SecuveriSignatureError as error:
            if error.code != "unknown_key":
                raise
            return _verify_result(jws, jwks=self.jwks(refresh=True), organization_id=audience)

    def get_result(self, verification_id: str) -> dict[str, Any]:
        """GET /v1/verifications/{id}/result, verified.

        `verification_id` is the verification id or the session id. Returns the
        verified payload plus `jws`, the signed result to keep as evidence.
        Raises SecuveriApiError with status 409 while the verification is still
        running; wait for the webhook.
        """
        body = self.request("GET", f"/v1/verifications/{quote(verification_id, safe='')}/result")
        jws = body["result"]
        payload = self.verify_result(jws)
        return {**payload, "jws": jws}

    def get_verification(self, verification_id: str) -> dict[str, Any]:
        """GET /v1/verifications/{id}: the plain summary of one finished verification."""
        return self.request("GET", f"/v1/verifications/{quote(verification_id, safe='')}")

    def list_verifications(self, **params: Any) -> dict[str, Any]:
        """GET /v1/verifications. Filters: `status`, `vendor_data`, `limit`, `starting_after`, `order`."""
        return self.request("GET", "/v1/verifications", params=params)

    def screen_person(self, *, idempotency_key: Optional[str] = None, **fields: Any) -> dict[str, Any]:
        """POST /v1/aml/screen: sanctions and PEP screening for one person.

        Fields: `name` or `names`, `date_of_birth`, `nationality`,
        `document_number`, `include_peps`, `include_adverse_media`, `reference`.
        Charged per call; reuse the same `idempotency_key` on retries.
        """
        headers = {"idempotency-key": idempotency_key} if idempotency_key else None
        return self.request("POST", "/v1/aml/screen", json_body=fields, headers=headers)

    def add_list_entry(self, **fields: Any) -> dict[str, Any]:
        """POST /v1/lists: `kind` (block or allow), `type`, `value`, optional `reason` and `expires_at`."""
        return self.request("POST", "/v1/lists", json_body=fields)

    def verify_webhook(
        self,
        raw_body: Body,
        signature: Optional[str],
        secret: str,
        *,
        jws: Optional[str] = None,
        tolerance_seconds: int = DEFAULT_TOLERANCE_SECONDS,
        now: Optional[float] = None,
    ) -> Any:
        """Checks the `secuveri-signature` header and, when you pass it, the `secuveri-jws` header."""
        event = _verify_webhook(raw_body, signature, secret, tolerance_seconds=tolerance_seconds, now=now)
        if jws:
            try:
                _verify_webhook_jws(raw_body, jws, self.jwks())
            except SecuveriSignatureError as error:
                if error.code != "unknown_key":
                    raise
                _verify_webhook_jws(raw_body, jws, self.jwks(refresh=True))
        return event
