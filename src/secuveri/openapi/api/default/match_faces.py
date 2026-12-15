from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.face_match import FaceMatch
from ...models.match_faces_files_body import MatchFacesFilesBody
from ...models.match_faces_json_body import MatchFacesJsonBody
from ...types import UNSET, Unset
from typing import cast
from typing import Union


def _get_kwargs(
    *,
    body: Union[
        MatchFacesFilesBody,
        MatchFacesJsonBody,
    ],
    idempotency_key: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/face/match",
    }

    if isinstance(body, MatchFacesFilesBody):
        _kwargs["files"] = body.to_multipart()

        headers["Content-Type"] = "multipart/form-data"
    if isinstance(body, MatchFacesJsonBody):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[Error, FaceMatch]]:
    if response.status_code == 200:
        response_200 = FaceMatch.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

    if response.status_code == 415:
        response_415 = Error.from_dict(response.json())

        return response_415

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
) -> Response[Union[Error, FaceMatch]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: Union[
        MatchFacesFilesBody,
        MatchFacesJsonBody,
    ],
    idempotency_key: Union[Unset, str] = UNSET,
) -> Response[Union[Error, FaceMatch]]:
    """Compare a selfie with a reference portrait

     The hosted face match on two images you send. MATCH when the score reaches `threshold` (default
    0.50; 0.50–0.75). CHF 0.10 per answered call, including NO_FACE answers; refunded when it could not
    run. Needs the face:match scope. Images are not stored.

    Args:
        idempotency_key (Union[Unset, str]):
        body (MatchFacesFilesBody):
        body (MatchFacesJsonBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, FaceMatch]]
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
    body: Union[
        MatchFacesFilesBody,
        MatchFacesJsonBody,
    ],
    idempotency_key: Union[Unset, str] = UNSET,
) -> Optional[Union[Error, FaceMatch]]:
    """Compare a selfie with a reference portrait

     The hosted face match on two images you send. MATCH when the score reaches `threshold` (default
    0.50; 0.50–0.75). CHF 0.10 per answered call, including NO_FACE answers; refunded when it could not
    run. Needs the face:match scope. Images are not stored.

    Args:
        idempotency_key (Union[Unset, str]):
        body (MatchFacesFilesBody):
        body (MatchFacesJsonBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, FaceMatch]
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: Union[
        MatchFacesFilesBody,
        MatchFacesJsonBody,
    ],
    idempotency_key: Union[Unset, str] = UNSET,
) -> Response[Union[Error, FaceMatch]]:
    """Compare a selfie with a reference portrait

     The hosted face match on two images you send. MATCH when the score reaches `threshold` (default
    0.50; 0.50–0.75). CHF 0.10 per answered call, including NO_FACE answers; refunded when it could not
    run. Needs the face:match scope. Images are not stored.

    Args:
        idempotency_key (Union[Unset, str]):
        body (MatchFacesFilesBody):
        body (MatchFacesJsonBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, FaceMatch]]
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
    body: Union[
        MatchFacesFilesBody,
        MatchFacesJsonBody,
    ],
    idempotency_key: Union[Unset, str] = UNSET,
) -> Optional[Union[Error, FaceMatch]]:
    """Compare a selfie with a reference portrait

     The hosted face match on two images you send. MATCH when the score reaches `threshold` (default
    0.50; 0.50–0.75). CHF 0.10 per answered call, including NO_FACE answers; refunded when it could not
    run. Needs the face:match scope. Images are not stored.

    Args:
        idempotency_key (Union[Unset, str]):
        body (MatchFacesFilesBody):
        body (MatchFacesJsonBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, FaceMatch]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
