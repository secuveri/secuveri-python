from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.workflow_patch import WorkflowPatch
from ...models.workflow_write_result import WorkflowWriteResult
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
    *,
    body: WorkflowPatch,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/workflows/{id}".format(
            id=id,
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[Error, WorkflowWriteResult]]:
    if response.status_code == 200:
        response_200 = WorkflowWriteResult.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = Error.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[Error, WorkflowWriteResult]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: Union[AuthenticatedClient, Client],
    body: WorkflowPatch,
) -> Response[Union[Error, WorkflowWriteResult]]:
    """Change a workflow

     Changes the fields sent; the others stay. A draft stays a draft. A published workflow stays
    published and the change applies to new verifications at once, as a save in the dashboard does
    (live: true in the response); verifications already started keep the definition they started with.
    The same checks as at publish apply to a published workflow's documents, and turning on the FINMA
    profile needs the plan that includes it. active: false takes a workflow out of use (sessions with it
    are refused) and can be undone; reactivating a production workflow takes a slot of the plan. The
    environment cannot change: copy the workflow in the dashboard instead. There is no DELETE. Needs the
    workflows:write scope.

    Args:
        id (UUID):
        body (WorkflowPatch): Any field of WorkflowInput, plus active.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, WorkflowWriteResult]]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: Union[AuthenticatedClient, Client],
    body: WorkflowPatch,
) -> Optional[Union[Error, WorkflowWriteResult]]:
    """Change a workflow

     Changes the fields sent; the others stay. A draft stays a draft. A published workflow stays
    published and the change applies to new verifications at once, as a save in the dashboard does
    (live: true in the response); verifications already started keep the definition they started with.
    The same checks as at publish apply to a published workflow's documents, and turning on the FINMA
    profile needs the plan that includes it. active: false takes a workflow out of use (sessions with it
    are refused) and can be undone; reactivating a production workflow takes a slot of the plan. The
    environment cannot change: copy the workflow in the dashboard instead. There is no DELETE. Needs the
    workflows:write scope.

    Args:
        id (UUID):
        body (WorkflowPatch): Any field of WorkflowInput, plus active.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, WorkflowWriteResult]
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: Union[AuthenticatedClient, Client],
    body: WorkflowPatch,
) -> Response[Union[Error, WorkflowWriteResult]]:
    """Change a workflow

     Changes the fields sent; the others stay. A draft stays a draft. A published workflow stays
    published and the change applies to new verifications at once, as a save in the dashboard does
    (live: true in the response); verifications already started keep the definition they started with.
    The same checks as at publish apply to a published workflow's documents, and turning on the FINMA
    profile needs the plan that includes it. active: false takes a workflow out of use (sessions with it
    are refused) and can be undone; reactivating a production workflow takes a slot of the plan. The
    environment cannot change: copy the workflow in the dashboard instead. There is no DELETE. Needs the
    workflows:write scope.

    Args:
        id (UUID):
        body (WorkflowPatch): Any field of WorkflowInput, plus active.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, WorkflowWriteResult]]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: Union[AuthenticatedClient, Client],
    body: WorkflowPatch,
) -> Optional[Union[Error, WorkflowWriteResult]]:
    """Change a workflow

     Changes the fields sent; the others stay. A draft stays a draft. A published workflow stays
    published and the change applies to new verifications at once, as a save in the dashboard does
    (live: true in the response); verifications already started keep the definition they started with.
    The same checks as at publish apply to a published workflow's documents, and turning on the FINMA
    profile needs the plan that includes it. active: false takes a workflow out of use (sessions with it
    are refused) and can be undone; reactivating a production workflow takes a slot of the plan. The
    environment cannot change: copy the workflow in the dashboard instead. There is no DELETE. Needs the
    workflows:write scope.

    Args:
        id (UUID):
        body (WorkflowPatch): Any field of WorkflowInput, plus active.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, WorkflowWriteResult]
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
