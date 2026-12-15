from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_audit_log_response_200 import ListAuditLogResponse200
from ...types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import Union
import datetime


def _get_kwargs(
    *,
    from_: Union[Unset, datetime.datetime] = UNSET,
    to: Union[Unset, datetime.datetime] = UNSET,
    after: Union[Unset, str] = UNSET,
    limit: Union[Unset, int] = 100,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_from_: Union[Unset, str] = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: Union[Unset, str] = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    params["after"] = after

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/audit-log",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[Error, ListAuditLogResponse200]]:
    if response.status_code == 200:
        response_200 = ListAuditLogResponse200.from_dict(response.json())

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
) -> Response[Union[Error, ListAuditLogResponse200]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    from_: Union[Unset, datetime.datetime] = UNSET,
    to: Union[Unset, datetime.datetime] = UNSET,
    after: Union[Unset, str] = UNSET,
    limit: Union[Unset, int] = 100,
) -> Response[Union[Error, ListAuditLogResponse200]]:
    """Read your organization's audit log

     Who viewed, exported, decided, changed or deleted what in your organization, sign-ins included, and
    what secuveri staff did with your data (source secuveri). Newest first. Each of your organization's
    entries carries the hash of the one before it (prev_hash, hash). Needs the audit:read scope, which a
    key only has when it was ticked by name.

    Args:
        from_ (Union[Unset, datetime.datetime]):
        to (Union[Unset, datetime.datetime]):
        after (Union[Unset, str]):
        limit (Union[Unset, int]):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, ListAuditLogResponse200]]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
        after=after,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    from_: Union[Unset, datetime.datetime] = UNSET,
    to: Union[Unset, datetime.datetime] = UNSET,
    after: Union[Unset, str] = UNSET,
    limit: Union[Unset, int] = 100,
) -> Optional[Union[Error, ListAuditLogResponse200]]:
    """Read your organization's audit log

     Who viewed, exported, decided, changed or deleted what in your organization, sign-ins included, and
    what secuveri staff did with your data (source secuveri). Newest first. Each of your organization's
    entries carries the hash of the one before it (prev_hash, hash). Needs the audit:read scope, which a
    key only has when it was ticked by name.

    Args:
        from_ (Union[Unset, datetime.datetime]):
        to (Union[Unset, datetime.datetime]):
        after (Union[Unset, str]):
        limit (Union[Unset, int]):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, ListAuditLogResponse200]
    """

    return sync_detailed(
        client=client,
        from_=from_,
        to=to,
        after=after,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    from_: Union[Unset, datetime.datetime] = UNSET,
    to: Union[Unset, datetime.datetime] = UNSET,
    after: Union[Unset, str] = UNSET,
    limit: Union[Unset, int] = 100,
) -> Response[Union[Error, ListAuditLogResponse200]]:
    """Read your organization's audit log

     Who viewed, exported, decided, changed or deleted what in your organization, sign-ins included, and
    what secuveri staff did with your data (source secuveri). Newest first. Each of your organization's
    entries carries the hash of the one before it (prev_hash, hash). Needs the audit:read scope, which a
    key only has when it was ticked by name.

    Args:
        from_ (Union[Unset, datetime.datetime]):
        to (Union[Unset, datetime.datetime]):
        after (Union[Unset, str]):
        limit (Union[Unset, int]):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, ListAuditLogResponse200]]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
        after=after,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    from_: Union[Unset, datetime.datetime] = UNSET,
    to: Union[Unset, datetime.datetime] = UNSET,
    after: Union[Unset, str] = UNSET,
    limit: Union[Unset, int] = 100,
) -> Optional[Union[Error, ListAuditLogResponse200]]:
    """Read your organization's audit log

     Who viewed, exported, decided, changed or deleted what in your organization, sign-ins included, and
    what secuveri staff did with your data (source secuveri). Newest first. Each of your organization's
    entries carries the hash of the one before it (prev_hash, hash). Needs the audit:read scope, which a
    key only has when it was ticked by name.

    Args:
        from_ (Union[Unset, datetime.datetime]):
        to (Union[Unset, datetime.datetime]):
        after (Union[Unset, str]):
        limit (Union[Unset, int]):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, ListAuditLogResponse200]
    """

    return (
        await asyncio_detailed(
            client=client,
            from_=from_,
            to=to,
            after=after,
            limit=limit,
        )
    ).parsed
