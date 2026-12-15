from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.kyb_declaration import KybDeclaration
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
    *,
    body: KybDeclaration,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/kyb/cases/{id}/declaration".format(
            id=id,
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[Any, Error]]:
    if response.status_code == 201:
        response_201 = cast(Any, None)
        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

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
) -> Response[Union[Any, Error]]:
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
    body: KybDeclaration,
) -> Response[Union[Any, Error]]:
    """Declare the beneficial owners

     Beneficial owners (ownership of 25% or more, or other control) or, where none can be identified, the
    controlling persons (management). Declared owners with an email or phone get a verification link
    when the workflow verifies beneficial owners. The applicant can also use the case's declaration_url.
    Needs kyb:write.

    Args:
        id (UUID):
        body (KybDeclaration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, Error]]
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
    body: KybDeclaration,
) -> Optional[Union[Any, Error]]:
    """Declare the beneficial owners

     Beneficial owners (ownership of 25% or more, or other control) or, where none can be identified, the
    controlling persons (management). Declared owners with an email or phone get a verification link
    when the workflow verifies beneficial owners. The applicant can also use the case's declaration_url.
    Needs kyb:write.

    Args:
        id (UUID):
        body (KybDeclaration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, Error]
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
    body: KybDeclaration,
) -> Response[Union[Any, Error]]:
    """Declare the beneficial owners

     Beneficial owners (ownership of 25% or more, or other control) or, where none can be identified, the
    controlling persons (management). Declared owners with an email or phone get a verification link
    when the workflow verifies beneficial owners. The applicant can also use the case's declaration_url.
    Needs kyb:write.

    Args:
        id (UUID):
        body (KybDeclaration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, Error]]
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
    body: KybDeclaration,
) -> Optional[Union[Any, Error]]:
    """Declare the beneficial owners

     Beneficial owners (ownership of 25% or more, or other control) or, where none can be identified, the
    controlling persons (management). Declared owners with an email or phone get a verification link
    when the workflow verifies beneficial owners. The applicant can also use the case's declaration_url.
    Needs kyb:write.

    Args:
        id (UUID):
        body (KybDeclaration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, Error]
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
