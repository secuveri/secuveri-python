from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_wallet_request_body import CreateWalletRequestBody
from ...models.create_wallet_request_response_201 import CreateWalletRequestResponse201
from ...models.error import Error
from typing import cast


def _get_kwargs(
    *,
    body: CreateWalletRequestBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/wallet-requests",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[CreateWalletRequestResponse201, Error]]:
    if response.status_code == 201:
        response_201 = CreateWalletRequestResponse201.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[CreateWalletRequestResponse201, Error]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: CreateWalletRequestBody,
) -> Response[Union[CreateWalletRequestResponse201, Error]]:
    """Ask a person's wallet for a registered verification query

     Creates a wallet presentation request on secuveri's swiyu verifier for one of your organization's
    registered verification queries (Settings, Verification queries), by its scope. secuveri sends
    exactly the registered DCQL query and verification_purpose, so the wallet shows your registered
    purpose. Show `deeplink` as a button on a phone, or open `qr_url` (a secuveri page with the request
    as a QR code) on a computer. Needs the sessions:write scope; at most 60 calls a minute.

    Args:
        body (CreateWalletRequestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[CreateWalletRequestResponse201, Error]]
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
    body: CreateWalletRequestBody,
) -> Optional[Union[CreateWalletRequestResponse201, Error]]:
    """Ask a person's wallet for a registered verification query

     Creates a wallet presentation request on secuveri's swiyu verifier for one of your organization's
    registered verification queries (Settings, Verification queries), by its scope. secuveri sends
    exactly the registered DCQL query and verification_purpose, so the wallet shows your registered
    purpose. Show `deeplink` as a button on a phone, or open `qr_url` (a secuveri page with the request
    as a QR code) on a computer. Needs the sessions:write scope; at most 60 calls a minute.

    Args:
        body (CreateWalletRequestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[CreateWalletRequestResponse201, Error]
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: CreateWalletRequestBody,
) -> Response[Union[CreateWalletRequestResponse201, Error]]:
    """Ask a person's wallet for a registered verification query

     Creates a wallet presentation request on secuveri's swiyu verifier for one of your organization's
    registered verification queries (Settings, Verification queries), by its scope. secuveri sends
    exactly the registered DCQL query and verification_purpose, so the wallet shows your registered
    purpose. Show `deeplink` as a button on a phone, or open `qr_url` (a secuveri page with the request
    as a QR code) on a computer. Needs the sessions:write scope; at most 60 calls a minute.

    Args:
        body (CreateWalletRequestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[CreateWalletRequestResponse201, Error]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    body: CreateWalletRequestBody,
) -> Optional[Union[CreateWalletRequestResponse201, Error]]:
    """Ask a person's wallet for a registered verification query

     Creates a wallet presentation request on secuveri's swiyu verifier for one of your organization's
    registered verification queries (Settings, Verification queries), by its scope. secuveri sends
    exactly the registered DCQL query and verification_purpose, so the wallet shows your registered
    purpose. Show `deeplink` as a button on a phone, or open `qr_url` (a secuveri page with the request
    as a QR code) on a computer. Needs the sessions:write scope; at most 60 calls a minute.

    Args:
        body (CreateWalletRequestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[CreateWalletRequestResponse201, Error]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
