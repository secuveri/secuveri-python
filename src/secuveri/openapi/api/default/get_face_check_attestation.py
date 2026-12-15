from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_face_check_attestation_response_200 import (
    GetFaceCheckAttestationResponse200,
)
from ...models.get_face_check_attestation_response_202 import (
    GetFaceCheckAttestationResponse202,
)
from ...models.get_face_check_attestation_response_409 import (
    GetFaceCheckAttestationResponse409,
)
from typing import cast


def _get_kwargs(
    *,
    nonce: str,
    client_id: str,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["nonce"] = nonce

    params["client_id"] = client_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/face-check/attestation",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        Error,
        GetFaceCheckAttestationResponse200,
        GetFaceCheckAttestationResponse202,
        GetFaceCheckAttestationResponse409,
    ]
]:
    if response.status_code == 200:
        response_200 = GetFaceCheckAttestationResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = GetFaceCheckAttestationResponse202.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = GetFaceCheckAttestationResponse409.from_dict(response.json())

        return response_409

    if response.status_code == 410:
        response_410 = Error.from_dict(response.json())

        return response_410

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        Error,
        GetFaceCheckAttestationResponse200,
        GetFaceCheckAttestationResponse202,
        GetFaceCheckAttestationResponse409,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    nonce: str,
    client_id: str,
) -> Response[
    Union[
        Error,
        GetFaceCheckAttestationResponse200,
        GetFaceCheckAttestationResponse202,
        GetFaceCheckAttestationResponse409,
    ]
]:
    """Signed attestation of a secuveri wallet face check, for an OpenID4VP verifier

     Public: no API key. The secuveri Wallet binds its face check (liveness selfie matched against the
    portrait of the holder's secuveri credential) to your presentation request. Call this with your
    request object's nonce and your client_id once you received the presentation. Returns a compact
    ES256 JWT with typ secuveri-face-check+jwt, signed with a key from /.well-known/jwks.json: aud is
    your client_id, nonce your nonce, face_check.verdict APPROVED, face_check.portrait_sha256 the
    SHA-256 of the reference portrait, which must equal the portrait_sha256 claim of the secuveri
    credential presented to you. Valid 5 minutes. Single use: the first successful call spends it. Only
    an approved face check yields a JWT.

    Args:
        nonce (str):
        client_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, GetFaceCheckAttestationResponse200, GetFaceCheckAttestationResponse202, GetFaceCheckAttestationResponse409]]
    """

    kwargs = _get_kwargs(
        nonce=nonce,
        client_id=client_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    nonce: str,
    client_id: str,
) -> Optional[
    Union[
        Error,
        GetFaceCheckAttestationResponse200,
        GetFaceCheckAttestationResponse202,
        GetFaceCheckAttestationResponse409,
    ]
]:
    """Signed attestation of a secuveri wallet face check, for an OpenID4VP verifier

     Public: no API key. The secuveri Wallet binds its face check (liveness selfie matched against the
    portrait of the holder's secuveri credential) to your presentation request. Call this with your
    request object's nonce and your client_id once you received the presentation. Returns a compact
    ES256 JWT with typ secuveri-face-check+jwt, signed with a key from /.well-known/jwks.json: aud is
    your client_id, nonce your nonce, face_check.verdict APPROVED, face_check.portrait_sha256 the
    SHA-256 of the reference portrait, which must equal the portrait_sha256 claim of the secuveri
    credential presented to you. Valid 5 minutes. Single use: the first successful call spends it. Only
    an approved face check yields a JWT.

    Args:
        nonce (str):
        client_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, GetFaceCheckAttestationResponse200, GetFaceCheckAttestationResponse202, GetFaceCheckAttestationResponse409]
    """

    return sync_detailed(
        client=client,
        nonce=nonce,
        client_id=client_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    nonce: str,
    client_id: str,
) -> Response[
    Union[
        Error,
        GetFaceCheckAttestationResponse200,
        GetFaceCheckAttestationResponse202,
        GetFaceCheckAttestationResponse409,
    ]
]:
    """Signed attestation of a secuveri wallet face check, for an OpenID4VP verifier

     Public: no API key. The secuveri Wallet binds its face check (liveness selfie matched against the
    portrait of the holder's secuveri credential) to your presentation request. Call this with your
    request object's nonce and your client_id once you received the presentation. Returns a compact
    ES256 JWT with typ secuveri-face-check+jwt, signed with a key from /.well-known/jwks.json: aud is
    your client_id, nonce your nonce, face_check.verdict APPROVED, face_check.portrait_sha256 the
    SHA-256 of the reference portrait, which must equal the portrait_sha256 claim of the secuveri
    credential presented to you. Valid 5 minutes. Single use: the first successful call spends it. Only
    an approved face check yields a JWT.

    Args:
        nonce (str):
        client_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, GetFaceCheckAttestationResponse200, GetFaceCheckAttestationResponse202, GetFaceCheckAttestationResponse409]]
    """

    kwargs = _get_kwargs(
        nonce=nonce,
        client_id=client_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    nonce: str,
    client_id: str,
) -> Optional[
    Union[
        Error,
        GetFaceCheckAttestationResponse200,
        GetFaceCheckAttestationResponse202,
        GetFaceCheckAttestationResponse409,
    ]
]:
    """Signed attestation of a secuveri wallet face check, for an OpenID4VP verifier

     Public: no API key. The secuveri Wallet binds its face check (liveness selfie matched against the
    portrait of the holder's secuveri credential) to your presentation request. Call this with your
    request object's nonce and your client_id once you received the presentation. Returns a compact
    ES256 JWT with typ secuveri-face-check+jwt, signed with a key from /.well-known/jwks.json: aud is
    your client_id, nonce your nonce, face_check.verdict APPROVED, face_check.portrait_sha256 the
    SHA-256 of the reference portrait, which must equal the portrait_sha256 claim of the secuveri
    credential presented to you. Valid 5 minutes. Single use: the first successful call spends it. Only
    an approved face check yields a JWT.

    Args:
        nonce (str):
        client_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, GetFaceCheckAttestationResponse200, GetFaceCheckAttestationResponse202, GetFaceCheckAttestationResponse409]
    """

    return (
        await asyncio_detailed(
            client=client,
            nonce=nonce,
            client_id=client_id,
        )
    ).parsed
