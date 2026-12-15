from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_wallet_request_response_201_status import (
    CreateWalletRequestResponse201Status,
)
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import Union
from uuid import UUID
import datetime


T = TypeVar("T", bound="CreateWalletRequestResponse201")


@_attrs_define
class CreateWalletRequestResponse201:
    """
    Attributes:
        id (Union[Unset, UUID]):
        scope (Union[Unset, str]):
        status (Union[Unset, CreateWalletRequestResponse201Status]):
        deeplink (Union[Unset, str]):  Example: https://wallet.secuveri.com/verify?client_id=…&request_uri=….
        qr_url (Union[Unset, str]):
        created_at (Union[Unset, datetime.datetime]):
    """

    id: Union[Unset, UUID] = UNSET
    scope: Union[Unset, str] = UNSET
    status: Union[Unset, CreateWalletRequestResponse201Status] = UNSET
    deeplink: Union[Unset, str] = UNSET
    qr_url: Union[Unset, str] = UNSET
    created_at: Union[Unset, datetime.datetime] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: Union[Unset, str] = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        scope = self.scope

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        deeplink = self.deeplink

        qr_url = self.qr_url

        created_at: Union[Unset, str] = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if scope is not UNSET:
            field_dict["scope"] = scope
        if status is not UNSET:
            field_dict["status"] = status
        if deeplink is not UNSET:
            field_dict["deeplink"] = deeplink
        if qr_url is not UNSET:
            field_dict["qr_url"] = qr_url
        if created_at is not UNSET:
            field_dict["created_at"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: Union[Unset, UUID]
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        scope = d.pop("scope", UNSET)

        _status = d.pop("status", UNSET)
        status: Union[Unset, CreateWalletRequestResponse201Status]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = CreateWalletRequestResponse201Status(_status)

        deeplink = d.pop("deeplink", UNSET)

        qr_url = d.pop("qr_url", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: Union[Unset, datetime.datetime]
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        create_wallet_request_response_201 = cls(
            id=id,
            scope=scope,
            status=status,
            deeplink=deeplink,
            qr_url=qr_url,
            created_at=created_at,
        )

        create_wallet_request_response_201.additional_properties = d
        return create_wallet_request_response_201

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
