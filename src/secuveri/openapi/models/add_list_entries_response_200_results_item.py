from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.add_list_entries_response_200_results_item_status import (
    AddListEntriesResponse200ResultsItemStatus,
)
from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
    from ..models.list_entry import ListEntry


T = TypeVar("T", bound="AddListEntriesResponse200ResultsItem")


@_attrs_define
class AddListEntriesResponse200ResultsItem:
    """
    Attributes:
        index (Union[Unset, int]):
        status (Union[Unset, AddListEntriesResponse200ResultsItemStatus]):
        error (Union[Unset, str]):
        entry (Union[Unset, ListEntry]):
    """

    index: Union[Unset, int] = UNSET
    status: Union[Unset, AddListEntriesResponse200ResultsItemStatus] = UNSET
    error: Union[Unset, str] = UNSET
    entry: Union[Unset, "ListEntry"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_entry import ListEntry

        index = self.index

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        error = self.error

        entry: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.entry, Unset):
            entry = self.entry.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if index is not UNSET:
            field_dict["index"] = index
        if status is not UNSET:
            field_dict["status"] = status
        if error is not UNSET:
            field_dict["error"] = error
        if entry is not UNSET:
            field_dict["entry"] = entry

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_entry import ListEntry

        d = dict(src_dict)
        index = d.pop("index", UNSET)

        _status = d.pop("status", UNSET)
        status: Union[Unset, AddListEntriesResponse200ResultsItemStatus]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = AddListEntriesResponse200ResultsItemStatus(_status)

        error = d.pop("error", UNSET)

        _entry = d.pop("entry", UNSET)
        entry: Union[Unset, ListEntry]
        if isinstance(_entry, Unset):
            entry = UNSET
        else:
            entry = ListEntry.from_dict(_entry)

        add_list_entries_response_200_results_item = cls(
            index=index,
            status=status,
            error=error,
            entry=entry,
        )

        add_list_entries_response_200_results_item.additional_properties = d
        return add_list_entries_response_200_results_item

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
