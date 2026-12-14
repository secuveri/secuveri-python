from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.workflow_catalog import WorkflowCatalog
from typing import cast


def _get_kwargs() -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/workflows/catalog",
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[Error, WorkflowCatalog]]:
    if response.status_code == 200:
        response_200 = WorkflowCatalog.from_dict(response.json())

        return response_200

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
) -> Response[Union[Error, WorkflowCatalog]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[Union[Error, WorkflowCatalog]]:
    """What a workflow can be built from

     Generated from the rules the server checks: every step with its name, description, price in CHF,
    options (id, description, default) and dependencies (requires: all of these steps; requires_one_of:
    at least one of each list); the settings a workflow takes (minimum_age, ip_countries,
    location_countries, video_hours, four_eyes, outcome_overrides with the reason codes that can be
    changed, score_thresholds, status_rules fields and checks, document_rules); and the countries and
    documents of the key's environment. countries is null with countries_error when the document catalog
    is unavailable. Needs the sessions:write or workflows:write scope; same setup rights as listing.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, WorkflowCatalog]]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[Union[Error, WorkflowCatalog]]:
    """What a workflow can be built from

     Generated from the rules the server checks: every step with its name, description, price in CHF,
    options (id, description, default) and dependencies (requires: all of these steps; requires_one_of:
    at least one of each list); the settings a workflow takes (minimum_age, ip_countries,
    location_countries, video_hours, four_eyes, outcome_overrides with the reason codes that can be
    changed, score_thresholds, status_rules fields and checks, document_rules); and the countries and
    documents of the key's environment. countries is null with countries_error when the document catalog
    is unavailable. Needs the sessions:write or workflows:write scope; same setup rights as listing.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, WorkflowCatalog]
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[Union[Error, WorkflowCatalog]]:
    """What a workflow can be built from

     Generated from the rules the server checks: every step with its name, description, price in CHF,
    options (id, description, default) and dependencies (requires: all of these steps; requires_one_of:
    at least one of each list); the settings a workflow takes (minimum_age, ip_countries,
    location_countries, video_hours, four_eyes, outcome_overrides with the reason codes that can be
    changed, score_thresholds, status_rules fields and checks, document_rules); and the countries and
    documents of the key's environment. countries is null with countries_error when the document catalog
    is unavailable. Needs the sessions:write or workflows:write scope; same setup rights as listing.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, WorkflowCatalog]]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[Union[Error, WorkflowCatalog]]:
    """What a workflow can be built from

     Generated from the rules the server checks: every step with its name, description, price in CHF,
    options (id, description, default) and dependencies (requires: all of these steps; requires_one_of:
    at least one of each list); the settings a workflow takes (minimum_age, ip_countries,
    location_countries, video_hours, four_eyes, outcome_overrides with the reason codes that can be
    changed, score_thresholds, status_rules fields and checks, document_rules); and the countries and
    documents of the key's environment. countries is null with countries_error when the document catalog
    is unavailable. Needs the sessions:write or workflows:write scope; same setup rights as listing.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, WorkflowCatalog]
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
