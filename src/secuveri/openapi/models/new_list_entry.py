from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.new_list_entry_kind import NewListEntryKind
from ..models.new_list_entry_type import NewListEntryType
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import cast, Union
from typing import Union
import datetime


T = TypeVar("T", bound="NewListEntry")


@_attrs_define
class NewListEntry:
    """
    Attributes:
        kind (NewListEntryKind):
        type_ (NewListEntryType): installation is the device id from a verification report; vendor_data is your id for
            the person; country is the document's issuing country (ISO alpha-2).
        value (str): For ip, an address or a CIDR range.
        reason (Union[Unset, str]):
        expires_at (Union[None, Unset, datetime.datetime]): Must be in the future.
    """

    kind: NewListEntryKind
    type_: NewListEntryType
    value: str
    reason: Union[Unset, str] = UNSET
    expires_at: Union[None, Unset, datetime.datetime] = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        type_ = self.type_.value

        value = self.value

        reason = self.reason

        expires_at: Union[None, Unset, str]
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "type": type_,
                "value": value,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = NewListEntryKind(d.pop("kind"))

        type_ = NewListEntryType(d.pop("type"))

        value = d.pop("value")

        reason = d.pop("reason", UNSET)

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

        new_list_entry = cls(
            kind=kind,
            type_=type_,
            value=value,
            reason=reason,
            expires_at=expires_at,
        )

        return new_list_entry
