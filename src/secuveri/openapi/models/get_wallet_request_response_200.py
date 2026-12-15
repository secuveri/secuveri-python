from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_wallet_request_response_200_status import (
    GetWalletRequestResponse200Status,
)
from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union
from uuid import UUID

if TYPE_CHECKING:
    from ..models.get_wallet_request_response_200_error_type_0 import (
        GetWalletRequestResponse200ErrorType0,
    )
    from ..models.get_wallet_request_response_200_claims_type_0 import (
        GetWalletRequestResponse200ClaimsType0,
    )


T = TypeVar("T", bound="GetWalletRequestResponse200")


@_attrs_define
class GetWalletRequestResponse200:
    """
    Attributes:
        id (Union[Unset, UUID]):
        scope (Union[Unset, str]):
        status (Union[Unset, GetWalletRequestResponse200Status]):
        claims (Union['GetWalletRequestResponse200ClaimsType0', None, Unset]):
        error (Union['GetWalletRequestResponse200ErrorType0', None, Unset]):
    """

    id: Union[Unset, UUID] = UNSET
    scope: Union[Unset, str] = UNSET
    status: Union[Unset, GetWalletRequestResponse200Status] = UNSET
    claims: Union["GetWalletRequestResponse200ClaimsType0", None, Unset] = UNSET
    error: Union["GetWalletRequestResponse200ErrorType0", None, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_wallet_request_response_200_error_type_0 import (
            GetWalletRequestResponse200ErrorType0,
        )
        from ..models.get_wallet_request_response_200_claims_type_0 import (
            GetWalletRequestResponse200ClaimsType0,
        )

        id: Union[Unset, str] = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        scope = self.scope

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        claims: Union[None, Unset, dict[str, Any]]
        if isinstance(self.claims, Unset):
            claims = UNSET
        elif isinstance(self.claims, GetWalletRequestResponse200ClaimsType0):
            claims = self.claims.to_dict()
        else:
            claims = self.claims

        error: Union[None, Unset, dict[str, Any]]
        if isinstance(self.error, Unset):
            error = UNSET
        elif isinstance(self.error, GetWalletRequestResponse200ErrorType0):
            error = self.error.to_dict()
        else:
            error = self.error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if scope is not UNSET:
            field_dict["scope"] = scope
        if status is not UNSET:
            field_dict["status"] = status
        if claims is not UNSET:
            field_dict["claims"] = claims
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_wallet_request_response_200_error_type_0 import (
            GetWalletRequestResponse200ErrorType0,
        )
        from ..models.get_wallet_request_response_200_claims_type_0 import (
            GetWalletRequestResponse200ClaimsType0,
        )

        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: Union[Unset, UUID]
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        scope = d.pop("scope", UNSET)

        _status = d.pop("status", UNSET)
        status: Union[Unset, GetWalletRequestResponse200Status]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = GetWalletRequestResponse200Status(_status)

        def _parse_claims(
            data: object,
        ) -> Union["GetWalletRequestResponse200ClaimsType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                claims_type_0 = GetWalletRequestResponse200ClaimsType0.from_dict(data)

                return claims_type_0
            except:  # noqa: E722
                pass
            return cast(
                Union["GetWalletRequestResponse200ClaimsType0", None, Unset], data
            )

        claims = _parse_claims(d.pop("claims", UNSET))

        def _parse_error(
            data: object,
        ) -> Union["GetWalletRequestResponse200ErrorType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                error_type_0 = GetWalletRequestResponse200ErrorType0.from_dict(data)

                return error_type_0
            except:  # noqa: E722
                pass
            return cast(
                Union["GetWalletRequestResponse200ErrorType0", None, Unset], data
            )

        error = _parse_error(d.pop("error", UNSET))

        get_wallet_request_response_200 = cls(
            id=id,
            scope=scope,
            status=status,
            claims=claims,
            error=error,
        )

        get_wallet_request_response_200.additional_properties = d
        return get_wallet_request_response_200

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
