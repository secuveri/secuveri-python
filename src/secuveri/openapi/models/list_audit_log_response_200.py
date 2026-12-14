from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from typing import cast, Union

if TYPE_CHECKING:
    from ..models.list_audit_log_response_200_entries_item import (
        ListAuditLogResponse200EntriesItem,
    )


T = TypeVar("T", bound="ListAuditLogResponse200")


@_attrs_define
class ListAuditLogResponse200:
    """
    Attributes:
        entries (list['ListAuditLogResponse200EntriesItem']):
        next_ (Union[None, str]):
    """

    entries: list["ListAuditLogResponse200EntriesItem"]
    next_: Union[None, str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_audit_log_response_200_entries_item import (
            ListAuditLogResponse200EntriesItem,
        )

        entries = []
        for entries_item_data in self.entries:
            entries_item = entries_item_data.to_dict()
            entries.append(entries_item)

        next_: Union[None, str]
        next_ = self.next_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "entries": entries,
                "next": next_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_audit_log_response_200_entries_item import (
            ListAuditLogResponse200EntriesItem,
        )

        d = dict(src_dict)
        entries = []
        _entries = d.pop("entries")
        for entries_item_data in _entries:
            entries_item = ListAuditLogResponse200EntriesItem.from_dict(
                entries_item_data
            )

            entries.append(entries_item)

        def _parse_next_(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        next_ = _parse_next_(d.pop("next"))

        list_audit_log_response_200 = cls(
            entries=entries,
            next_=next_,
        )

        list_audit_log_response_200.additional_properties = d
        return list_audit_log_response_200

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
