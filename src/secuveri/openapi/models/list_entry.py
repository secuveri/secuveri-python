from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.list_entry_entry_type import ListEntryEntryType
from ..models.list_entry_kind import ListEntryKind
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import cast, Union
from typing import Union
from uuid import UUID
import datetime


T = TypeVar("T", bound="ListEntry")


@_attrs_define
class ListEntry:
    """
    Attributes:
        id (Union[Unset, UUID]):
        kind (Union[Unset, ListEntryKind]):
        entry_type (Union[Unset, ListEntryEntryType]):
        hint (Union[Unset, str]): A masked hint for emails, phones, devices and vendor_data; the address or range for
            ip, the code for country.
        reason (Union[Unset, str]):
        source_verification_id (Union[None, Unset, str]): Set when blocked from a verification.
        created_at (Union[Unset, datetime.datetime]):
        expires_at (Union[None, Unset, datetime.datetime]):
    """

    id: Union[Unset, UUID] = UNSET
    kind: Union[Unset, ListEntryKind] = UNSET
    entry_type: Union[Unset, ListEntryEntryType] = UNSET
    hint: Union[Unset, str] = UNSET
    reason: Union[Unset, str] = UNSET
    source_verification_id: Union[None, Unset, str] = UNSET
    created_at: Union[Unset, datetime.datetime] = UNSET
    expires_at: Union[None, Unset, datetime.datetime] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: Union[Unset, str] = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        kind: Union[Unset, str] = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        entry_type: Union[Unset, str] = UNSET
        if not isinstance(self.entry_type, Unset):
            entry_type = self.entry_type.value

        hint = self.hint

        reason = self.reason

        source_verification_id: Union[None, Unset, str]
        if isinstance(self.source_verification_id, Unset):
            source_verification_id = UNSET
        else:
            source_verification_id = self.source_verification_id

        created_at: Union[Unset, str] = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        expires_at: Union[None, Unset, str]
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if entry_type is not UNSET:
            field_dict["entry_type"] = entry_type
        if hint is not UNSET:
            field_dict["hint"] = hint
        if reason is not UNSET:
            field_dict["reason"] = reason
        if source_verification_id is not UNSET:
            field_dict["source_verification_id"] = source_verification_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at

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

        _kind = d.pop("kind", UNSET)
        kind: Union[Unset, ListEntryKind]
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = ListEntryKind(_kind)

        _entry_type = d.pop("entry_type", UNSET)
        entry_type: Union[Unset, ListEntryEntryType]
        if isinstance(_entry_type, Unset):
            entry_type = UNSET
        else:
            entry_type = ListEntryEntryType(_entry_type)

        hint = d.pop("hint", UNSET)

        reason = d.pop("reason", UNSET)

        def _parse_source_verification_id(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        source_verification_id = _parse_source_verification_id(
            d.pop("source_verification_id", UNSET)
        )

        _created_at = d.pop("created_at", UNSET)
        created_at: Union[Unset, datetime.datetime]
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        def _parse_expires_at(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = isoparse(data)

                return expires_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        expires_at = _parse_expires_at(d.pop("expires_at", UNSET))

        list_entry = cls(
            id=id,
            kind=kind,
            entry_type=entry_type,
            hint=hint,
            reason=reason,
            source_verification_id=source_verification_id,
            created_at=created_at,
            expires_at=expires_at,
        )

        list_entry.additional_properties = d
        return list_entry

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
