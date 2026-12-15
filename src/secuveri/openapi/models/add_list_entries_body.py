from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
    from ..models.new_list_entry import NewListEntry


T = TypeVar("T", bound="AddListEntriesBody")


@_attrs_define
class AddListEntriesBody:
    """
    Attributes:
        entries (list['NewListEntry']):
    """

    entries: list["NewListEntry"]

    def to_dict(self) -> dict[str, Any]:
        from ..models.new_list_entry import NewListEntry

        entries = []
        for entries_item_data in self.entries:
            entries_item = entries_item_data.to_dict()
            entries.append(entries_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "entries": entries,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.new_list_entry import NewListEntry

        d = dict(src_dict)
        entries = []
        _entries = d.pop("entries")
        for entries_item_data in _entries:
            entries_item = NewListEntry.from_dict(entries_item_data)

            entries.append(entries_item)

        add_list_entries_body = cls(
            entries=entries,
        )

        return add_list_entries_body
