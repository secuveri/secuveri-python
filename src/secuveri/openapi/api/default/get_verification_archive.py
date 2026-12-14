from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from typing import cast


def _get_kwargs(
    id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/verifications/{id}/archive".format(
            id=id,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Error]:
    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[Error]:
    """Download everything held about a verification

     A ZIP for your own archive or when you move away: media/* (every stored image and recording),
    record.json (the full record with the identity read, checks, scores, decision, reviewer actions and
    the audit trail) result.jws (the signed result, as GET /v1/verifications/{id}/result returns it),
    finma-record.json (the signed FINMA identification record, when the workflow used that profile),
    model-versions.json (the SHA-256 of each model that decided the checks), jwks.json (the public keys
    at export time, so every signature can be checked offline after a key rotation) and manifest.json
    with the SHA-256 of each file and anything missing. manifest.jws is a detached ES256 JWS over
    manifest.json; check it with jwks.json or /.well-known/jwks.json. The archive is self-contained for
    your 10-year record keeping (AMLA Art. 7). Walk GET /v1/verifications and call this for each id to
    export everything. It contains personal and biometric data. Needs the verifications:export scope,
    which a key only has when it was ticked by name.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[Error]:
    """Download everything held about a verification

     A ZIP for your own archive or when you move away: media/* (every stored image and recording),
    record.json (the full record with the identity read, checks, scores, decision, reviewer actions and
    the audit trail) result.jws (the signed result, as GET /v1/verifications/{id}/result returns it),
    finma-record.json (the signed FINMA identification record, when the workflow used that profile),
    model-versions.json (the SHA-256 of each model that decided the checks), jwks.json (the public keys
    at export time, so every signature can be checked offline after a key rotation) and manifest.json
    with the SHA-256 of each file and anything missing. manifest.jws is a detached ES256 JWS over
    manifest.json; check it with jwks.json or /.well-known/jwks.json. The archive is self-contained for
    your 10-year record keeping (AMLA Art. 7). Walk GET /v1/verifications and call this for each id to
    export everything. It contains personal and biometric data. Needs the verifications:export scope,
    which a key only has when it was ticked by name.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[Error]:
    """Download everything held about a verification

     A ZIP for your own archive or when you move away: media/* (every stored image and recording),
    record.json (the full record with the identity read, checks, scores, decision, reviewer actions and
    the audit trail) result.jws (the signed result, as GET /v1/verifications/{id}/result returns it),
    finma-record.json (the signed FINMA identification record, when the workflow used that profile),
    model-versions.json (the SHA-256 of each model that decided the checks), jwks.json (the public keys
    at export time, so every signature can be checked offline after a key rotation) and manifest.json
    with the SHA-256 of each file and anything missing. manifest.jws is a detached ES256 JWS over
    manifest.json; check it with jwks.json or /.well-known/jwks.json. The archive is self-contained for
    your 10-year record keeping (AMLA Art. 7). Walk GET /v1/verifications and call this for each id to
    export everything. It contains personal and biometric data. Needs the verifications:export scope,
    which a key only has when it was ticked by name.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[Error]:
    """Download everything held about a verification

     A ZIP for your own archive or when you move away: media/* (every stored image and recording),
    record.json (the full record with the identity read, checks, scores, decision, reviewer actions and
    the audit trail) result.jws (the signed result, as GET /v1/verifications/{id}/result returns it),
    finma-record.json (the signed FINMA identification record, when the workflow used that profile),
    model-versions.json (the SHA-256 of each model that decided the checks), jwks.json (the public keys
    at export time, so every signature can be checked offline after a key rotation) and manifest.json
    with the SHA-256 of each file and anything missing. manifest.jws is a detached ES256 JWS over
    manifest.json; check it with jwks.json or /.well-known/jwks.json. The archive is self-contained for
    your 10-year record keeping (AMLA Art. 7). Walk GET /v1/verifications and call this for each id to
    export everything. It contains personal and biometric data. Needs the verifications:export scope,
    which a key only has when it was ticked by name.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
