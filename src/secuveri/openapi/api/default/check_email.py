from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.check_email_body import CheckEmailBody
from ...models.check_email_response_200 import CheckEmailResponse200
from ...models.error import Error
from typing import cast


def _get_kwargs(
    *,
    body: CheckEmailBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/email/check",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[CheckEmailResponse200, Error]]:
    if response.status_code == 200:
        response_200 = CheckEmailResponse200.from_dict(response.json())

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
) -> Response[Union[CheckEmailResponse200, Error]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: CheckEmailBody,
) -> Response[Union[CheckEmailResponse200, Error]]:
    """Check an email address (free)

     What secuveri knows about an address: whether it is well formed, on a disposable (throwaway) list,
    at a free mailbox provider such as Gmail, a role address such as info@, and whether its domain
    receives mail. business is true for a company address that receives mail. No message is sent, the
    mailbox is not probed and nothing is stored. Free, also with sandbox keys. Needs the email:check
    scope; at most 300 addresses a minute, 50 per request.

    Args:
        body (CheckEmailBody): Either email, or emails with up to 50 addresses.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[CheckEmailResponse200, Error]]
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
    body: CheckEmailBody,
) -> Optional[Union[CheckEmailResponse200, Error]]:
    """Check an email address (free)

     What secuveri knows about an address: whether it is well formed, on a disposable (throwaway) list,
    at a free mailbox provider such as Gmail, a role address such as info@, and whether its domain
    receives mail. business is true for a company address that receives mail. No message is sent, the
    mailbox is not probed and nothing is stored. Free, also with sandbox keys. Needs the email:check
    scope; at most 300 addresses a minute, 50 per request.

    Args:
        body (CheckEmailBody): Either email, or emails with up to 50 addresses.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[CheckEmailResponse200, Error]
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: CheckEmailBody,
) -> Response[Union[CheckEmailResponse200, Error]]:
    """Check an email address (free)

     What secuveri knows about an address: whether it is well formed, on a disposable (throwaway) list,
    at a free mailbox provider such as Gmail, a role address such as info@, and whether its domain
    receives mail. business is true for a company address that receives mail. No message is sent, the
    mailbox is not probed and nothing is stored. Free, also with sandbox keys. Needs the email:check
    scope; at most 300 addresses a minute, 50 per request.

    Args:
        body (CheckEmailBody): Either email, or emails with up to 50 addresses.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[CheckEmailResponse200, Error]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    body: CheckEmailBody,
) -> Optional[Union[CheckEmailResponse200, Error]]:
    """Check an email address (free)

     What secuveri knows about an address: whether it is well formed, on a disposable (throwaway) list,
    at a free mailbox provider such as Gmail, a role address such as info@, and whether its domain
    receives mail. business is true for a company address that receives mail. No message is sent, the
    mailbox is not probed and nothing is stored. Free, also with sandbox keys. Needs the email:check
    scope; at most 300 addresses a minute, 50 per request.

    Args:
        body (CheckEmailBody): Either email, or emails with up to 50 addresses.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[CheckEmailResponse200, Error]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
