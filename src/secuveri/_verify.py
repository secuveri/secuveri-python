"""Webhook signatures and signed results, checked locally.

These functions work without an API client, for example in a webhook handler
that only has the endpoint's signing secret, or with a JWKS you saved.
"""

from __future__ import annotations

import base64
import binascii
import hashlib
import hmac
import json
import re
import time
from typing import Any, Mapping, Optional, Union

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.asymmetric.utils import encode_dss_signature

from ._errors import SecuveriSignatureError

__all__ = [
    "base64url_decode",
    "base64url_encode",
    "parse_signature_header",
    "verify_result",
    "verify_webhook",
    "verify_webhook_jws",
]

RESULT_TYP = "secuveri-result+jwt"
DEFAULT_TOLERANCE_SECONDS = 300

Body = Union[str, bytes, bytearray, memoryview]

_B64URL = re.compile(r"^[A-Za-z0-9_-]*$")
_HEX = re.compile(r"^(?:[0-9a-fA-F]{2})+$")
_TIMESTAMP = re.compile(r"^\d{1,12}$")


def base64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def base64url_decode(text: str) -> bytes:
    if not isinstance(text, str) or not _B64URL.match(text):
        raise SecuveriSignatureError("malformed_jws", "Invalid base64url")
    try:
        return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))
    except (binascii.Error, ValueError) as error:
        raise SecuveriSignatureError("malformed_jws", "Invalid base64url") from error


def _bytes(body: Body) -> bytes:
    if isinstance(body, str):
        return body.encode("utf-8")
    return bytes(body)


def parse_signature_header(header: str) -> Optional[dict[str, Any]]:
    """Parses `t=<unix seconds>,v1=<hex>[,v1=<hex>]`. Returns None when malformed."""
    timestamp: Optional[int] = None
    signatures: list[str] = []
    for part in header.split(","):
        key, sep, value = part.partition("=")
        key, value = key.strip(), value.strip()
        if not sep or not key:
            continue
        if key == "t" and timestamp is None and _TIMESTAMP.match(value):
            timestamp = int(value)
        if key == "v1" and value:
            signatures.append(value)
    if timestamp is None or not signatures:
        return None
    return {"timestamp": timestamp, "signatures": signatures}


def verify_webhook(
    raw_body: Body,
    signature_header: Optional[str],
    secret: str,
    *,
    tolerance_seconds: int = DEFAULT_TOLERANCE_SECONDS,
    now: Optional[float] = None,
) -> Any:
    """Checks the `secuveri-signature` header of a webhook and returns the parsed event.

    `raw_body` must be the body exactly as received, before any JSON parsing.
    The header is an HMAC-SHA256 of `<t>.<raw body>` with the endpoint's
    signing secret (`whsec_...`). Any of several `v1` values may match, which
    covers a secret change. Timestamps more than `tolerance_seconds` away from
    now are refused.
    """
    if not secret:
        raise TypeError("secuveri: verify_webhook needs the endpoint's signing secret")
    if not signature_header:
        raise SecuveriSignatureError("missing_header", "No secuveri-signature header")
    parsed = parse_signature_header(signature_header)
    if parsed is None:
        raise SecuveriSignatureError("malformed_header", "Malformed secuveri-signature header")
    current = time.time() if now is None else now
    if abs(current - parsed["timestamp"]) > tolerance_seconds:
        raise SecuveriSignatureError("timestamp_out_of_range", "Webhook timestamp is outside the tolerance")

    body = _bytes(raw_body)
    expected = hmac.new(secret.encode("utf-8"), f"{parsed['timestamp']}.".encode("ascii") + body, hashlib.sha256).digest()
    valid = False
    for candidate in parsed["signatures"]:
        if _HEX.match(candidate) and hmac.compare_digest(bytes.fromhex(candidate), expected):
            valid = True
    if not valid:
        raise SecuveriSignatureError("invalid_signature", "Webhook signature does not match")
    try:
        return json.loads(body.decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as error:
        raise SecuveriSignatureError("malformed_body", "Webhook body is not JSON") from error


def _split(jws: str) -> list[str]:
    parts = jws.split(".") if isinstance(jws, str) else []
    if len(parts) != 3:
        raise SecuveriSignatureError("malformed_jws", "Not a compact JWS")
    return parts


def _read_header(encoded: str) -> dict[str, Any]:
    try:
        header = json.loads(base64url_decode(encoded).decode("utf-8"))
    except (SecuveriSignatureError, UnicodeDecodeError, ValueError) as error:
        raise SecuveriSignatureError("malformed_jws", "Malformed JWS header") from error
    if not isinstance(header, dict):
        raise SecuveriSignatureError("malformed_jws", "Malformed JWS header")
    return header


def _check_signature(header: Mapping[str, Any], signing_input: str, signature: str, jwks: Mapping[str, Any]) -> None:
    if header.get("alg") != "ES256":
        raise SecuveriSignatureError("unsupported_algorithm", "Expected an ES256 signature")
    jwk = next((key for key in jwks.get("keys") or [] if key.get("kid") == header.get("kid")), None)
    if jwk is None:
        raise SecuveriSignatureError("unknown_key", "Unknown signing key; fetch the JWKS again")
    if jwk.get("kty") != "EC" or jwk.get("crv") != "P-256":
        raise SecuveriSignatureError("unsupported_algorithm", "Expected a P-256 key")
    try:
        x = int.from_bytes(base64url_decode(jwk["x"]), "big")
        y = int.from_bytes(base64url_decode(jwk["y"]), "big")
        public_key = ec.EllipticCurvePublicNumbers(x, y, ec.SECP256R1()).public_key()
    except (KeyError, ValueError, SecuveriSignatureError) as error:
        raise SecuveriSignatureError("unknown_key", "The signing key in the JWKS is not usable") from error
    raw = base64url_decode(signature)
    if len(raw) != 64:
        raise SecuveriSignatureError("invalid_signature", "Invalid signature")
    der = encode_dss_signature(int.from_bytes(raw[:32], "big"), int.from_bytes(raw[32:], "big"))
    try:
        public_key.verify(der, signing_input.encode("ascii"), ec.ECDSA(hashes.SHA256()))
    except InvalidSignature as error:
        raise SecuveriSignatureError("invalid_signature", "Invalid signature") from error


def verify_result(jws: str, *, jwks: Mapping[str, Any], organization_id: Optional[str]) -> dict[str, Any]:
    """Verifies a signed result (compact ES256 JWS) and returns its payload.

    The key is picked from `jwks` by the `kid` in the JWS header. When
    `organization_id` is a string, the payload's `aud` must equal it; pass None
    only if you check the audience yourself.
    """
    encoded_header, encoded_payload, signature = _split(jws)
    if not encoded_payload:
        raise SecuveriSignatureError("malformed_jws", "Detached JWS: use verify_webhook_jws")
    header = _read_header(encoded_header)
    typ = header.get("typ")
    if typ and typ != RESULT_TYP:
        raise SecuveriSignatureError("malformed_jws", f"Unexpected JWS type {typ}")
    _check_signature(header, f"{encoded_header}.{encoded_payload}", signature, jwks)
    try:
        payload = json.loads(base64url_decode(encoded_payload).decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as error:
        raise SecuveriSignatureError("malformed_jws", "Malformed JWS payload") from error
    if not isinstance(payload, dict):
        raise SecuveriSignatureError("malformed_jws", "Malformed JWS payload")
    if organization_id is not None and payload.get("aud") != organization_id:
        raise SecuveriSignatureError("wrong_audience", "The result is for another organization")
    return payload


def verify_webhook_jws(raw_body: Body, jws_header: str, jwks: Mapping[str, Any]) -> dict[str, Any]:
    """Checks the `secuveri-jws` header: a detached ES256 JWS of the raw webhook body."""
    encoded_header, encoded_payload, signature = _split(jws_header)
    if encoded_payload:
        raise SecuveriSignatureError("malformed_jws", "Expected a detached JWS")
    header = _read_header(encoded_header)
    payload = base64url_encode(_bytes(raw_body))
    _check_signature(header, f"{encoded_header}.{payload}", signature, jwks)
    iat = header.get("iat")
    return {"iat": iat if isinstance(iat, (int, float)) else None}
