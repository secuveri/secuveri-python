from __future__ import annotations

import json
from typing import Any

import pytest
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.asymmetric.utils import decode_dss_signature

from secuveri import base64url_encode


class SigningKey:
    """A throwaway P-256 key that signs JWS the way secuveri does (ES256, raw r||s)."""

    def __init__(self, kid: str = "test-key") -> None:
        self.kid = kid
        self.private_key = ec.generate_private_key(ec.SECP256R1())

    @property
    def jwk(self) -> dict[str, Any]:
        numbers = self.private_key.public_key().public_numbers()
        return {
            "kty": "EC",
            "crv": "P-256",
            "kid": self.kid,
            "x": base64url_encode(numbers.x.to_bytes(32, "big")),
            "y": base64url_encode(numbers.y.to_bytes(32, "big")),
        }

    def _sign(self, signing_input: str) -> str:
        der = self.private_key.sign(signing_input.encode("ascii"), ec.ECDSA(hashes.SHA256()))
        r, s = decode_dss_signature(der)
        return base64url_encode(r.to_bytes(32, "big") + s.to_bytes(32, "big"))

    def sign(self, payload: dict[str, Any], typ: str = "secuveri-result+jwt") -> str:
        header = base64url_encode(json.dumps({"alg": "ES256", "kid": self.kid, "typ": typ}).encode())
        body = base64url_encode(json.dumps(payload).encode())
        return f"{header}.{body}.{self._sign(f'{header}.{body}')}"

    def sign_detached(self, raw_body: bytes) -> str:
        header = base64url_encode(json.dumps({"alg": "ES256", "kid": self.kid, "iat": 1765000000}).encode())
        return f"{header}..{self._sign(f'{header}.{base64url_encode(raw_body)}')}"


@pytest.fixture()
def signing_key() -> SigningKey:
    return SigningKey()
