from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_entry_result import ListEntryResult
from ...models.new_list_entry import NewListEntry
from typing import cast


def _get_kwargs(
    *,
    body: NewListEntry,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/lists",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[Error, ListEntryResult]]:
    if response.status_code == 200:
        response_200 = ListEntryResult.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = ListEntryResult.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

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
) -> Response[Union[Error, ListEntryResult]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: NewListEntry,
) -> Response[Union[Error, ListEntryResult]]:
    """Block or allow one value

     A blocked value declines a verification that presents it (LIST_BLOCK; a workflow can send it to
    review instead). An allowed value skips the velocity, IP-country and risky-contact holds. The value
    is normalized first (emails lower-cased, phones as E.164, IPs and CIDR ranges, two-letter
    countries); adding an active value returns the existing entry with 200. An expired matching entry is
    reactivated with the requested expiry and returned with 200. Needs the lists:write scope.

    Args:
        body (NewListEntry):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, ListEntryResult]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    body: NewListEntry,
) -> Optional[Union[Error, ListEntryResult]]:
    """Block or allow one value

     A blocked value declines a verification that presents it (LIST_BLOCK; a workflow can send it to
    review instead). An allowed value skips the velocity, IP-country and risky-contact holds. The value
    is normalized first (emails lower-cased, phones as E.164, IPs and CIDR ranges, two-letter
    countries); adding an active value returns the existing entry with 200. An expired matching entry is
    reactivated with the requested expiry and returned with 200. Needs the lists:write scope.

    Args:
        body (NewListEntry):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, ListEntryResult]
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: NewListEntry,
) -> Response[Union[Error, ListEntryResult]]:
    """Block or allow one value

     A blocked value declines a verification that presents it (LIST_BLOCK; a workflow can send it to
    review instead). An allowed value skips the velocity, IP-country and risky-contact holds. The value
    is normalized first (emails lower-cased, phones as E.164, IPs and CIDR ranges, two-letter
    countries); adding an active value returns the existing entry with 200. An expired matching entry is
    reactivated with the requested expiry and returned with 200. Needs the lists:write scope.

    Args:
        body (NewListEntry):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, ListEntryResult]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    body: NewListEntry,
) -> Optional[Union[Error, ListEntryResult]]:
    """Block or allow one value

     A blocked value declines a verification that presents it (LIST_BLOCK; a workflow can send it to
    review instead). An allowed value skips the velocity, IP-country and risky-contact holds. The value
    is normalized first (emails lower-cased, phones as E.164, IPs and CIDR ranges, two-letter
    countries); adding an active value returns the existing entry with 200. An expired matching entry is
    reactivated with the requested expiry and returned with 200. Needs the lists:write scope.

    Args:
        body (NewListEntry):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, ListEntryResult]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
