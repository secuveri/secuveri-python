"""secuveri: identity and age verification API client for Python.

    from secuveri import Secuveri

    client = Secuveri(api_key="sk_test_...")
    session = client.create_session(workflow_id="...", vendor_data="customer-1042")
    result = client.get_result(session["verification_id"])

Website: https://secuveri.com
Docs: https://app.secuveri.com/docs
"""

from ._client import DEFAULT_BASE_URL, Secuveri
from ._errors import SecuveriApiError, SecuveriError, SecuveriSignatureError
from ._verify import (
    base64url_decode,
    base64url_encode,
    parse_signature_header,
    verify_result,
    verify_webhook,
    verify_webhook_jws,
)
from ._version import __version__

__all__ = [
    "DEFAULT_BASE_URL",
    "Secuveri",
    "SecuveriApiError",
    "SecuveriError",
    "SecuveriSignatureError",
    "__version__",
    "base64url_decode",
    "base64url_encode",
    "parse_signature_header",
    "verify_result",
    "verify_webhook",
    "verify_webhook_jws",
]
