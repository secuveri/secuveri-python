from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.workflow_write_result import WorkflowWriteResult
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/workflows/{id}/publish".format(
            id=id,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[Error, WorkflowWriteResult]]:
    if response.status_code == 200:
        response_200 = WorkflowWriteResult.from_dict(response.json())

        return response_200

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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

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
) -> Response[Union[Error, WorkflowWriteResult]]:
    """Publish a workflow

     Makes the workflow the one new verifications with its workflow_id run. Checked like publishing in
    the dashboard: the definition, the documents against the environment's catalog, the FINMA profile
    against the plan, and, for an active production workflow, a free slot of the plan. Publishing a
    published workflow again is allowed. Publishing changes which checks real verifications go through:
    confirm with the person responsible first. Needs the workflows:write scope (a key issued through
    Connect with secuveri: the workflows:write setup right).

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, WorkflowWriteResult]]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[Union[Error, WorkflowWriteResult]]:
    """Publish a workflow

     Makes the workflow the one new verifications with its workflow_id run. Checked like publishing in
    the dashboard: the definition, the documents against the environment's catalog, the FINMA profile
    against the plan, and, for an active production workflow, a free slot of the plan. Publishing a
    published workflow again is allowed. Publishing changes which checks real verifications go through:
    confirm with the person responsible first. Needs the workflows:write scope (a key issued through
    Connect with secuveri: the workflows:write setup right).

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, WorkflowWriteResult]
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[Union[Error, WorkflowWriteResult]]:
    """Publish a workflow

     Makes the workflow the one new verifications with its workflow_id run. Checked like publishing in
    the dashboard: the definition, the documents against the environment's catalog, the FINMA profile
    against the plan, and, for an active production workflow, a free slot of the plan. Publishing a
    published workflow again is allowed. Publishing changes which checks real verifications go through:
    confirm with the person responsible first. Needs the workflows:write scope (a key issued through
    Connect with secuveri: the workflows:write setup right).

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, WorkflowWriteResult]]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[Union[Error, WorkflowWriteResult]]:
    """Publish a workflow

     Makes the workflow the one new verifications with its workflow_id run. Checked like publishing in
    the dashboard: the definition, the documents against the environment's catalog, the FINMA profile
    against the plan, and, for an active production workflow, a free slot of the plan. Publishing a
    published workflow again is allowed. Publishing changes which checks real verifications go through:
    confirm with the person responsible first. Needs the workflows:write scope (a key issued through
    Connect with secuveri: the workflows:write setup right).

    Args:
        id (UUID):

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
        )
    ).parsed
