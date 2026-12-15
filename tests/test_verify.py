from __future__ import annotations

import hashlib
import hmac
import json

import pytest

from secuveri import SecuveriSignatureError, parse_signature_header, verify_result, verify_webhook, verify_webhook_jws

SECRET = "whsec_test"
NOW = 1765000000
BODY = json.dumps({"id": "evt_1", "type": "verification.completed", "data": {"verification_id": "VRF-1"}})


def sign(body: str, timestamp: int = NOW, secret: str = SECRET) -> str:
    digest = hmac.new(secret.encode(), f"{timestamp}.{body}".encode(), hashlib.sha256).hexdigest()
    return f"t={timestamp},v1={digest}"


def test_parse_signature_header() -> None:
    assert parse_signature_header("t=12,v1=ab,v1=cd") == {"timestamp": 12, "signatures": ["ab", "cd"]}
    assert parse_signature_header("v1=ab") is None


def test_verify_webhook_accepts_a_valid_signature() -> None:
    event = verify_webhook(BODY, sign(BODY), SECRET, now=NOW)
    assert event["type"] == "verification.completed"
    assert verify_webhook(BODY.encode(), sign(BODY), SECRET, now=NOW + 100)["id"] == "evt_1"


def test_verify_webhook_accepts_any_matching_v1() -> None:
    header = sign(BODY, secret="whsec_old") + "," + sign(BODY).split(",")[1]
    assert verify_webhook(BODY, header, SECRET, now=NOW)["id"] == "evt_1"


@pytest.mark.parametrize(
    "header, now, code",
    [
        (None, NOW, "missing_header"),
        ("nonsense", NOW, "malformed_header"),
        (sign(BODY), NOW + 301, "timestamp_out_of_range"),
        (sign(BODY, secret="whsec_other"), NOW, "invalid_signature"),
        (sign(BODY + " "), NOW, "invalid_signature"),
    ],
)
def test_verify_webhook_refuses(header, now, code) -> None:
    with pytest.raises(SecuveriSignatureError) as caught:
        verify_webhook(BODY, header, SECRET, now=now)
    assert caught.value.code == code


def test_verify_result(signing_key) -> None:
    jws = signing_key.sign({"aud": "org_1", "sub": "VRF-1"})
    jwks = {"keys": [signing_key.jwk]}
    assert verify_result(jws, jwks=jwks, organization_id="org_1")["sub"] == "VRF-1"

    tampered = jws.split(".")
    tampered[1] = tampered[1][:-2] + ("AA" if tampered[1][-2:] != "AA" else "BB")
    with pytest.raises(SecuveriSignatureError) as caught:
        verify_result(".".join(tampered), jwks=jwks, organization_id="org_1")
    assert caught.value.code in ("invalid_signature", "malformed_jws")

    with pytest.raises(SecuveriSignatureError) as caught:
        verify_result(jws, jwks={"keys": []}, organization_id="org_1")
    assert caught.value.code == "unknown_key"


def test_verify_webhook_jws(signing_key) -> None:
    jws = signing_key.sign_detached(BODY.encode())
    assert verify_webhook_jws(BODY, jws, {"keys": [signing_key.jwk]}) == {"iat": 1765000000}
    with pytest.raises(SecuveriSignatureError):
        verify_webhook_jws(BODY + " ", jws, {"keys": [signing_key.jwk]})
