from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delete_verification_response_200 import DeleteVerificationResponse200
from ...models.error import Error
from typing import cast


def _get_kwargs(
    id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/verifications/{id}".format(
            id=id,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[DeleteVerificationResponse200, Error]]:
    if response.status_code == 200:
        response_200 = DeleteVerificationResponse200.from_dict(response.json())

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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[DeleteVerificationResponse200, Error]]:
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
) -> Response[Union[DeleteVerificationResponse200, Error]]:
    """Erase a verification permanently

     Deletes the verification, its images, its report and everything keyed to it, as deleting it in the
    dashboard does. It cannot be undone; only the entry in your audit log remains, and encrypted
    database backups keep it for at most 30 days. Needs the verifications:delete scope, which a key only
    has when it was ticked by name.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[DeleteVerificationResponse200, Error]]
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
) -> Optional[Union[DeleteVerificationResponse200, Error]]:
    """Erase a verification permanently

     Deletes the verification, its images, its report and everything keyed to it, as deleting it in the
    dashboard does. It cannot be undone; only the entry in your audit log remains, and encrypted
    database backups keep it for at most 30 days. Needs the verifications:delete scope, which a key only
    has when it was ticked by name.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[DeleteVerificationResponse200, Error]
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[Union[DeleteVerificationResponse200, Error]]:
    """Erase a verification permanently

     Deletes the verification, its images, its report and everything keyed to it, as deleting it in the
    dashboard does. It cannot be undone; only the entry in your audit log remains, and encrypted
    database backups keep it for at most 30 days. Needs the verifications:delete scope, which a key only
    has when it was ticked by name.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[DeleteVerificationResponse200, Error]]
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
) -> Optional[Union[DeleteVerificationResponse200, Error]]:
    """Erase a verification permanently

     Deletes the verification, its images, its report and everything keyed to it, as deleting it in the
    dashboard does. It cannot be undone; only the entry in your audit log remains, and encrypted
    database backups keep it for at most 30 days. Needs the verifications:delete scope, which a key only
    has when it was ticked by name.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[DeleteVerificationResponse200, Error]
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
