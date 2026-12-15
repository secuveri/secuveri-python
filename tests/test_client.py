from __future__ import annotations

import json

import httpx
import pytest

import secuveri
from secuveri import DEFAULT_BASE_URL, Secuveri, SecuveriApiError, SecuveriSignatureError
from secuveri.openapi.api.default import get_verification


def test_import() -> None:
    assert secuveri.__version__ == "0.1.0"
    assert secuveri.Secuveri is Secuveri
    assert DEFAULT_BASE_URL == "https://api-verify.secuveri.com"


def test_construction() -> None:
    client = Secuveri(api_key="sk_test_abc")
    assert client.sandbox is True
    assert client.base_url == DEFAULT_BASE_URL
    assert client.organization_id is None

    live = Secuveri(api_key="sk_live_abc", base_url="http://localhost:3011/", organization_id="org_1")
    assert live.sandbox is False
    assert live.base_url == "http://localhost:3011"
    assert live.organization_id == "org_1"


def test_construction_needs_a_key() -> None:
    with pytest.raises(ValueError):
        Secuveri(api_key="")


def test_create_session_sends_key_body_and_idempotency_key() -> None:
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["method"] = request.method
        seen["url"] = str(request.url)
        seen["headers"] = request.headers
        seen["body"] = json.loads(request.content)
        return httpx.Response(
            200,
            json={
                "session_id": "6f1c2e0a-8f43-4f7e-9a51-2b7c1d9e4a10",
                "verification_id": "VRF-7KQ2M9XA",
                "status": "CREATED",
                "session_token": "token",
                "url": "https://verify.secuveri.com/verification/VRF-7KQ2M9XA?t=token",
            },
        )

    client = Secuveri(api_key="sk_test_abc", transport=httpx.MockTransport(handler))
    session = client.create_session(
        workflow_id="wf_1", vendor_data="customer-1042", idempotency_key="signup-1042"
    )

    assert session["verification_id"] == "VRF-7KQ2M9XA"
    assert seen["method"] == "POST"
    assert seen["url"] == "https://api-verify.secuveri.com/v1/sessions"
    assert seen["headers"]["x-api-key"] == "sk_test_abc"
    assert seen["headers"]["idempotency-key"] == "signup-1042"
    assert seen["headers"]["user-agent"] == f"secuveri-python/{secuveri.__version__}"
    assert seen["body"] == {"workflow_id": "wf_1", "vendor_data": "customer-1042"}


def test_api_errors_raise() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(409, json={"message": "Not finished yet", "code": "not_finished"})

    client = Secuveri(api_key="sk_test_abc", transport=httpx.MockTransport(handler))
    with pytest.raises(SecuveriApiError) as caught:
        client.get_verification("VRF-1")
    assert caught.value.status == 409
    assert caught.value.code == "not_finished"


def test_list_verifications_drops_empty_params() -> None:
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["params"] = dict(request.url.params)
        return httpx.Response(200, json={"verifications": [], "has_more": False})

    client = Secuveri(api_key="sk_test_abc", transport=httpx.MockTransport(handler))
    page = client.list_verifications(status="COMPLETE", limit=10, vendor_data=None)
    assert page == {"verifications": [], "has_more": False}
    assert seen["params"] == {"status": "COMPLETE", "limit": "10"}


def test_get_result_verifies_the_signature(signing_key) -> None:
    payload = {"iss": "https://api-verify.secuveri.com", "aud": "org_1", "sub": "VRF-1", "verification": {"status": "COMPLETE", "verdict": "APPROVED"}}
    jws = signing_key.sign(payload)

    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/.well-known/jwks.json":
            return httpx.Response(200, json={"keys": [signing_key.jwk]})
        assert request.url.path == "/v1/verifications/VRF-1/result"
        return httpx.Response(200, json={"result": jws})

    client = Secuveri(api_key="sk_test_abc", organization_id="org_1", transport=httpx.MockTransport(handler))
    result = client.get_result("VRF-1")
    assert result["verification"]["verdict"] == "APPROVED"
    assert result["jws"] == jws

    other_org = Secuveri(api_key="sk_test_abc", organization_id="org_2", transport=httpx.MockTransport(handler))
    with pytest.raises(SecuveriSignatureError) as caught:
        other_org.get_result("VRF-1")
    assert caught.value.code == "wrong_audience"


def test_generated_client_uses_the_api_key() -> None:
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["key"] = request.headers.get("x-api-key")
        seen["path"] = request.url.path
        return httpx.Response(404, json={"message": "Not found", "code": "not_found"})

    client = Secuveri(api_key="sk_test_abc", transport=httpx.MockTransport(handler))
    response = get_verification.sync_detailed("VRF-1", client=client.api)
    assert response.status_code == 404
    assert seen == {"key": "sk_test_abc", "path": "/v1/verifications/VRF-1"}
