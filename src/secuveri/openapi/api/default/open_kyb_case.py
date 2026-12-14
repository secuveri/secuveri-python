from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.kyb_case import KybCase
from ...models.kyb_open_case import KybOpenCase
from ...types import UNSET, Unset
from typing import cast
from typing import Union


def _get_kwargs(
    *,
    body: KybOpenCase,
    idempotency_key: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/kyb/cases",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[Error, KybCase]]:
    if response.status_code == 200:
        response_200 = KybCase.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = KybCase.from_dict(response.json())

        return response_201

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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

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
) -> Response[Union[Error, KybCase]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: KybOpenCase,
    idempotency_key: Union[Unset, str] = UNSET,
) -> Response[Union[Error, KybCase]]:
    """Open a business verification (KYB) case

     Looks the company up in the Swiss commercial register (Zefix and the UID register) by UID, or by
    name when exactly one company has that name; with country set to another country, in that country's
    register or GLEIF (foreign cases always hold with KYB_REGISTER_LIMITED for a person to check who may
    sign), lists its registered persons with their roles and signing authority, derives beneficial owner
    candidates (GmbH partners holding 25% or more), and screens the company and its persons against the
    sanctions and PEP lists. workflow_id names a published workflow with the Business Verification step;
    its other steps are what each person's verification runs. Charged once per case when the register
    found the company (pricing: business-verification). Needs kyb:write. Send Idempotency-Key to get the
    same case back on retries for 24 hours.

    Args:
        idempotency_key (Union[Unset, str]):
        body (KybOpenCase):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, KybCase]]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    body: KybOpenCase,
    idempotency_key: Union[Unset, str] = UNSET,
) -> Optional[Union[Error, KybCase]]:
    """Open a business verification (KYB) case

     Looks the company up in the Swiss commercial register (Zefix and the UID register) by UID, or by
    name when exactly one company has that name; with country set to another country, in that country's
    register or GLEIF (foreign cases always hold with KYB_REGISTER_LIMITED for a person to check who may
    sign), lists its registered persons with their roles and signing authority, derives beneficial owner
    candidates (GmbH partners holding 25% or more), and screens the company and its persons against the
    sanctions and PEP lists. workflow_id names a published workflow with the Business Verification step;
    its other steps are what each person's verification runs. Charged once per case when the register
    found the company (pricing: business-verification). Needs kyb:write. Send Idempotency-Key to get the
    same case back on retries for 24 hours.

    Args:
        idempotency_key (Union[Unset, str]):
        body (KybOpenCase):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, KybCase]
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: KybOpenCase,
    idempotency_key: Union[Unset, str] = UNSET,
) -> Response[Union[Error, KybCase]]:
    """Open a business verification (KYB) case

     Looks the company up in the Swiss commercial register (Zefix and the UID register) by UID, or by
    name when exactly one company has that name; with country set to another country, in that country's
    register or GLEIF (foreign cases always hold with KYB_REGISTER_LIMITED for a person to check who may
    sign), lists its registered persons with their roles and signing authority, derives beneficial owner
    candidates (GmbH partners holding 25% or more), and screens the company and its persons against the
    sanctions and PEP lists. workflow_id names a published workflow with the Business Verification step;
    its other steps are what each person's verification runs. Charged once per case when the register
    found the company (pricing: business-verification). Needs kyb:write. Send Idempotency-Key to get the
    same case back on retries for 24 hours.

    Args:
        idempotency_key (Union[Unset, str]):
        body (KybOpenCase):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, KybCase]]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    body: KybOpenCase,
    idempotency_key: Union[Unset, str] = UNSET,
) -> Optional[Union[Error, KybCase]]:
    """Open a business verification (KYB) case

     Looks the company up in the Swiss commercial register (Zefix and the UID register) by UID, or by
    name when exactly one company has that name; with country set to another country, in that country's
    register or GLEIF (foreign cases always hold with KYB_REGISTER_LIMITED for a person to check who may
    sign), lists its registered persons with their roles and signing authority, derives beneficial owner
    candidates (GmbH partners holding 25% or more), and screens the company and its persons against the
    sanctions and PEP lists. workflow_id names a published workflow with the Business Verification step;
    its other steps are what each person's verification runs. Charged once per case when the register
    found the company (pricing: business-verification). Needs kyb:write. Send Idempotency-Key to get the
    same case back on retries for 24 hours.

    Args:
        idempotency_key (Union[Unset, str]):
        body (KybOpenCase):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, KybCase]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
