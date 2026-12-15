from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_workflows_response_200 import ListWorkflowsResponse200
from ...models.list_workflows_status import ListWorkflowsStatus
from ...types import UNSET, Unset
from typing import cast
from typing import Union


def _get_kwargs(
    *,
    status: Union[Unset, ListWorkflowsStatus] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_status: Union[Unset, str] = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/workflows",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[Error, ListWorkflowsResponse200]]:
    if response.status_code == 200:
        response_200 = ListWorkflowsResponse200.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[Error, ListWorkflowsResponse200]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    status: Union[Unset, ListWorkflowsStatus] = UNSET,
) -> Response[Union[Error, ListWorkflowsResponse200]]:
    """List your workflows

     Without status: the organization's published, active workflows of the key's environment, sorted by
    name, with id, name, environment, minimum_age and steps, for picking a workflow_id. With
    status=published, draft or all: the full definitions of the key's environment (published includes
    deactivated ones). Needs the sessions:write or workflows:write scope. A key issued through Connect
    with secuveri also needs its connection to include the workflows:read or workflows:write setup
    right, and workflows:write to see drafts; otherwise it gets 403. At most 120 calls per minute per
    organization.

    Args:
        status (Union[Unset, ListWorkflowsStatus]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, ListWorkflowsResponse200]]
    """

    kwargs = _get_kwargs(
        status=status,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    status: Union[Unset, ListWorkflowsStatus] = UNSET,
) -> Optional[Union[Error, ListWorkflowsResponse200]]:
    """List your workflows

     Without status: the organization's published, active workflows of the key's environment, sorted by
    name, with id, name, environment, minimum_age and steps, for picking a workflow_id. With
    status=published, draft or all: the full definitions of the key's environment (published includes
    deactivated ones). Needs the sessions:write or workflows:write scope. A key issued through Connect
    with secuveri also needs its connection to include the workflows:read or workflows:write setup
    right, and workflows:write to see drafts; otherwise it gets 403. At most 120 calls per minute per
    organization.

    Args:
        status (Union[Unset, ListWorkflowsStatus]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, ListWorkflowsResponse200]
    """

    return sync_detailed(
        client=client,
        status=status,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    status: Union[Unset, ListWorkflowsStatus] = UNSET,
) -> Response[Union[Error, ListWorkflowsResponse200]]:
    """List your workflows

     Without status: the organization's published, active workflows of the key's environment, sorted by
    name, with id, name, environment, minimum_age and steps, for picking a workflow_id. With
    status=published, draft or all: the full definitions of the key's environment (published includes
    deactivated ones). Needs the sessions:write or workflows:write scope. A key issued through Connect
    with secuveri also needs its connection to include the workflows:read or workflows:write setup
    right, and workflows:write to see drafts; otherwise it gets 403. At most 120 calls per minute per
    organization.

    Args:
        status (Union[Unset, ListWorkflowsStatus]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, ListWorkflowsResponse200]]
    """

    kwargs = _get_kwargs(
        status=status,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    status: Union[Unset, ListWorkflowsStatus] = UNSET,
) -> Optional[Union[Error, ListWorkflowsResponse200]]:
    """List your workflows

     Without status: the organization's published, active workflows of the key's environment, sorted by
    name, with id, name, environment, minimum_age and steps, for picking a workflow_id. With
    status=published, draft or all: the full definitions of the key's environment (published includes
    deactivated ones). Needs the sessions:write or workflows:write scope. A key issued through Connect
    with secuveri also needs its connection to include the workflows:read or workflows:write setup
    right, and workflows:write to see drafts; otherwise it gets 403. At most 120 calls per minute per
    organization.

    Args:
        status (Union[Unset, ListWorkflowsStatus]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, ListWorkflowsResponse200]
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
        )
    ).parsed
