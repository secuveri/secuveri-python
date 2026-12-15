from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_entries_kind import ListEntriesKind
from ...models.list_entries_response_200 import ListEntriesResponse200
from ...models.list_entries_type import ListEntriesType
from ...types import UNSET, Unset
from typing import cast
from typing import Union


def _get_kwargs(
    *,
    kind: Union[Unset, ListEntriesKind] = UNSET,
    type_: Union[Unset, ListEntriesType] = UNSET,
    limit: Union[Unset, int] = 50,
    offset: Union[Unset, int] = 0,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_kind: Union[Unset, str] = UNSET
    if not isinstance(kind, Unset):
        json_kind = kind.value

    params["kind"] = json_kind

    json_type_: Union[Unset, str] = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_.value

    params["type"] = json_type_

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/lists",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[Error, ListEntriesResponse200]]:
    if response.status_code == 200:
        response_200 = ListEntriesResponse200.from_dict(response.json())

        return response_200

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[Error, ListEntriesResponse200]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    kind: Union[Unset, ListEntriesKind] = UNSET,
    type_: Union[Unset, ListEntriesType] = UNSET,
    limit: Union[Unset, int] = 50,
    offset: Union[Unset, int] = 0,
) -> Response[Union[Error, ListEntriesResponse200]]:
    """Read your block and allow list entries

     Newest first. Contacts, devices and vendor_data are stored only as a keyed fingerprint, so an entry
    shows a masked hint, never the value. Needs the lists:read scope. At most 300 list calls per minute
    per organization.

    Args:
        kind (Union[Unset, ListEntriesKind]):
        type_ (Union[Unset, ListEntriesType]):
        limit (Union[Unset, int]):  Default: 50.
        offset (Union[Unset, int]):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, ListEntriesResponse200]]
    """

    kwargs = _get_kwargs(
        kind=kind,
        type_=type_,
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    kind: Union[Unset, ListEntriesKind] = UNSET,
    type_: Union[Unset, ListEntriesType] = UNSET,
    limit: Union[Unset, int] = 50,
    offset: Union[Unset, int] = 0,
) -> Optional[Union[Error, ListEntriesResponse200]]:
    """Read your block and allow list entries

     Newest first. Contacts, devices and vendor_data are stored only as a keyed fingerprint, so an entry
    shows a masked hint, never the value. Needs the lists:read scope. At most 300 list calls per minute
    per organization.

    Args:
        kind (Union[Unset, ListEntriesKind]):
        type_ (Union[Unset, ListEntriesType]):
        limit (Union[Unset, int]):  Default: 50.
        offset (Union[Unset, int]):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, ListEntriesResponse200]
    """

    return sync_detailed(
        client=client,
        kind=kind,
        type_=type_,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    kind: Union[Unset, ListEntriesKind] = UNSET,
    type_: Union[Unset, ListEntriesType] = UNSET,
    limit: Union[Unset, int] = 50,
    offset: Union[Unset, int] = 0,
) -> Response[Union[Error, ListEntriesResponse200]]:
    """Read your block and allow list entries

     Newest first. Contacts, devices and vendor_data are stored only as a keyed fingerprint, so an entry
    shows a masked hint, never the value. Needs the lists:read scope. At most 300 list calls per minute
    per organization.

    Args:
        kind (Union[Unset, ListEntriesKind]):
        type_ (Union[Unset, ListEntriesType]):
        limit (Union[Unset, int]):  Default: 50.
        offset (Union[Unset, int]):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, ListEntriesResponse200]]
    """

    kwargs = _get_kwargs(
        kind=kind,
        type_=type_,
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    kind: Union[Unset, ListEntriesKind] = UNSET,
    type_: Union[Unset, ListEntriesType] = UNSET,
    limit: Union[Unset, int] = 50,
    offset: Union[Unset, int] = 0,
) -> Optional[Union[Error, ListEntriesResponse200]]:
    """Read your block and allow list entries

     Newest first. Contacts, devices and vendor_data are stored only as a keyed fingerprint, so an entry
    shows a masked hint, never the value. Needs the lists:read scope. At most 300 list calls per minute
    per organization.

    Args:
        kind (Union[Unset, ListEntriesKind]):
        type_ (Union[Unset, ListEntriesType]):
        limit (Union[Unset, int]):  Default: 50.
        offset (Union[Unset, int]):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, ListEntriesResponse200]
    """

    return (
        await asyncio_detailed(
            client=client,
            kind=kind,
            type_=type_,
            limit=limit,
            offset=offset,
        )
    ).parsed
