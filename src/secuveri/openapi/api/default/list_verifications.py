from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_verifications_order import ListVerificationsOrder
from ...models.list_verifications_response_200 import ListVerificationsResponse200
from ...models.list_verifications_status import ListVerificationsStatus
from ...types import UNSET, Unset
from typing import cast
from typing import Union


def _get_kwargs(
    *,
    status: Union[Unset, ListVerificationsStatus] = UNSET,
    vendor_data: Union[Unset, str] = UNSET,
    limit: Union[Unset, int] = 25,
    starting_after: Union[Unset, str] = UNSET,
    order: Union[Unset, ListVerificationsOrder] = ListVerificationsOrder.CREATED_AT,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_status: Union[Unset, str] = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params["vendor_data"] = vendor_data

    params["limit"] = limit

    params["starting_after"] = starting_after

    json_order: Union[Unset, str] = UNSET
    if not isinstance(order, Unset):
        json_order = order.value

    params["order"] = json_order

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/verifications",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[Error, ListVerificationsResponse200]]:
    if response.status_code == 200:
        response_200 = ListVerificationsResponse200.from_dict(response.json())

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
) -> Response[Union[Error, ListVerificationsResponse200]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    status: Union[Unset, ListVerificationsStatus] = UNSET,
    vendor_data: Union[Unset, str] = UNSET,
    limit: Union[Unset, int] = 25,
    starting_after: Union[Unset, str] = UNSET,
    order: Union[Unset, ListVerificationsOrder] = ListVerificationsOrder.CREATED_AT,
) -> Response[Union[Error, ListVerificationsResponse200]]:
    """List finished verifications

     Newest first (by created_at, or by completed_at with order=completed_at), as plain JSON: ids,
    status, verdict, reason and times, no personal data. Only verifications of the key's environment,
    and for a key issued through Connect with secuveri only the sessions it created, unless its
    connection includes the results:read-all setup right. Rely on the signed result (GET
    /v1/verifications/{id}/result) for decisions. Needs the results:read scope. At most 300 calls per
    minute per organization.

    Args:
        status (Union[Unset, ListVerificationsStatus]):
        vendor_data (Union[Unset, str]):
        limit (Union[Unset, int]):  Default: 25.
        starting_after (Union[Unset, str]):
        order (Union[Unset, ListVerificationsOrder]):  Default: ListVerificationsOrder.CREATED_AT.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, ListVerificationsResponse200]]
    """

    kwargs = _get_kwargs(
        status=status,
        vendor_data=vendor_data,
        limit=limit,
        starting_after=starting_after,
        order=order,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    status: Union[Unset, ListVerificationsStatus] = UNSET,
    vendor_data: Union[Unset, str] = UNSET,
    limit: Union[Unset, int] = 25,
    starting_after: Union[Unset, str] = UNSET,
    order: Union[Unset, ListVerificationsOrder] = ListVerificationsOrder.CREATED_AT,
) -> Optional[Union[Error, ListVerificationsResponse200]]:
    """List finished verifications

     Newest first (by created_at, or by completed_at with order=completed_at), as plain JSON: ids,
    status, verdict, reason and times, no personal data. Only verifications of the key's environment,
    and for a key issued through Connect with secuveri only the sessions it created, unless its
    connection includes the results:read-all setup right. Rely on the signed result (GET
    /v1/verifications/{id}/result) for decisions. Needs the results:read scope. At most 300 calls per
    minute per organization.

    Args:
        status (Union[Unset, ListVerificationsStatus]):
        vendor_data (Union[Unset, str]):
        limit (Union[Unset, int]):  Default: 25.
        starting_after (Union[Unset, str]):
        order (Union[Unset, ListVerificationsOrder]):  Default: ListVerificationsOrder.CREATED_AT.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, ListVerificationsResponse200]
    """

    return sync_detailed(
        client=client,
        status=status,
        vendor_data=vendor_data,
        limit=limit,
        starting_after=starting_after,
        order=order,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    status: Union[Unset, ListVerificationsStatus] = UNSET,
    vendor_data: Union[Unset, str] = UNSET,
    limit: Union[Unset, int] = 25,
    starting_after: Union[Unset, str] = UNSET,
    order: Union[Unset, ListVerificationsOrder] = ListVerificationsOrder.CREATED_AT,
) -> Response[Union[Error, ListVerificationsResponse200]]:
    """List finished verifications

     Newest first (by created_at, or by completed_at with order=completed_at), as plain JSON: ids,
    status, verdict, reason and times, no personal data. Only verifications of the key's environment,
    and for a key issued through Connect with secuveri only the sessions it created, unless its
    connection includes the results:read-all setup right. Rely on the signed result (GET
    /v1/verifications/{id}/result) for decisions. Needs the results:read scope. At most 300 calls per
    minute per organization.

    Args:
        status (Union[Unset, ListVerificationsStatus]):
        vendor_data (Union[Unset, str]):
        limit (Union[Unset, int]):  Default: 25.
        starting_after (Union[Unset, str]):
        order (Union[Unset, ListVerificationsOrder]):  Default: ListVerificationsOrder.CREATED_AT.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, ListVerificationsResponse200]]
    """

    kwargs = _get_kwargs(
        status=status,
        vendor_data=vendor_data,
        limit=limit,
        starting_after=starting_after,
        order=order,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    status: Union[Unset, ListVerificationsStatus] = UNSET,
    vendor_data: Union[Unset, str] = UNSET,
    limit: Union[Unset, int] = 25,
    starting_after: Union[Unset, str] = UNSET,
    order: Union[Unset, ListVerificationsOrder] = ListVerificationsOrder.CREATED_AT,
) -> Optional[Union[Error, ListVerificationsResponse200]]:
    """List finished verifications

     Newest first (by created_at, or by completed_at with order=completed_at), as plain JSON: ids,
    status, verdict, reason and times, no personal data. Only verifications of the key's environment,
    and for a key issued through Connect with secuveri only the sessions it created, unless its
    connection includes the results:read-all setup right. Rely on the signed result (GET
    /v1/verifications/{id}/result) for decisions. Needs the results:read scope. At most 300 calls per
    minute per organization.

    Args:
        status (Union[Unset, ListVerificationsStatus]):
        vendor_data (Union[Unset, str]):
        limit (Union[Unset, int]):  Default: 25.
        starting_after (Union[Unset, str]):
        order (Union[Unset, ListVerificationsOrder]):  Default: ListVerificationsOrder.CREATED_AT.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, ListVerificationsResponse200]
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            vendor_data=vendor_data,
            limit=limit,
            starting_after=starting_after,
            order=order,
        )
    ).parsed
