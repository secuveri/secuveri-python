from __future__ import annotations

from typing import Optional


class SecuveriError(Exception):
    """Base class for the errors this package raises."""


class SecuveriApiError(SecuveriError):
    """A non-2xx answer from the secuveri API.

    `status` is the HTTP status. On `get_result`, 409 means the verification
    has not finished yet: wait for the webhook.
    """

    def __init__(self, status: int, message: str, code: Optional[str] = None) -> None:
        super().__init__(message)
        self.status = status
        self.message = message
        self.code = code

    def __repr__(self) -> str:
        return f"SecuveriApiError(status={self.status!r}, code={self.code!r}, message={self.message!r})"


class SecuveriSignatureError(SecuveriError):
    """A webhook signature or a signed result (JWS) did not check out.

    `code` is one of: missing_header, malformed_header, timestamp_out_of_range,
    invalid_signature, malformed_body, malformed_jws, unsupported_algorithm,
    unknown_key, wrong_audience.
    """

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
