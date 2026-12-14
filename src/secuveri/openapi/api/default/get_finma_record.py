from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_finma_record_response_200 import GetFinmaRecordResponse200
from typing import cast


def _get_kwargs(
    id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/verifications/{id}/finma-record".format(
            id=id,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[Error, GetFinmaRecordResponse200]]:
    if response.status_code == 200:
        response_200 = GetFinmaRecordResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[Error, GetFinmaRecordResponse200]]:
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
) -> Response[Union[Error, GetFinmaRecordResponse200]]:
    """Read the FINMA identification record of a finished verification

     For workflows with the FINMA online identification profile (Circular 2016/7). Lists each requirement
    with its margin number (Rz), the evidence secuveri recorded and an outcome, the randomly selected
    security features with their seed and results, the beneficial owner declaration, timestamps and
    reviewer actions. `signature` is a compact ES256 JWS over the same record (check it with /.well-
    known/jwks.json) so an archived copy can be verified. Needs the results:read scope. Archive it
    yourself: secuveri deletes personal data and media on its retention clocks.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, GetFinmaRecordResponse200]]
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
) -> Optional[Union[Error, GetFinmaRecordResponse200]]:
    """Read the FINMA identification record of a finished verification

     For workflows with the FINMA online identification profile (Circular 2016/7). Lists each requirement
    with its margin number (Rz), the evidence secuveri recorded and an outcome, the randomly selected
    security features with their seed and results, the beneficial owner declaration, timestamps and
    reviewer actions. `signature` is a compact ES256 JWS over the same record (check it with /.well-
    known/jwks.json) so an archived copy can be verified. Needs the results:read scope. Archive it
    yourself: secuveri deletes personal data and media on its retention clocks.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, GetFinmaRecordResponse200]
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[Union[Error, GetFinmaRecordResponse200]]:
    """Read the FINMA identification record of a finished verification

     For workflows with the FINMA online identification profile (Circular 2016/7). Lists each requirement
    with its margin number (Rz), the evidence secuveri recorded and an outcome, the randomly selected
    security features with their seed and results, the beneficial owner declaration, timestamps and
    reviewer actions. `signature` is a compact ES256 JWS over the same record (check it with /.well-
    known/jwks.json) so an archived copy can be verified. Needs the results:read scope. Archive it
    yourself: secuveri deletes personal data and media on its retention clocks.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, GetFinmaRecordResponse200]]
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
) -> Optional[Union[Error, GetFinmaRecordResponse200]]:
    """Read the FINMA identification record of a finished verification

     For workflows with the FINMA online identification profile (Circular 2016/7). Lists each requirement
    with its margin number (Rz), the evidence secuveri recorded and an outcome, the randomly selected
    security features with their seed and results, the beneficial owner declaration, timestamps and
    reviewer actions. `signature` is a compact ES256 JWS over the same record (check it with /.well-
    known/jwks.json) so an archived copy can be verified. Needs the results:read scope. Archive it
    yourself: secuveri deletes personal data and media on its retention clocks.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, GetFinmaRecordResponse200]
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
