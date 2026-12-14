from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
    from ..models.list_entry import ListEntry


T = TypeVar("T", bound="ListEntryResult")


@_attrs_define
class ListEntryResult:
    """
    Attributes:
        entry (Union['ListEntry', None, Unset]):
        created (Union[Unset, bool]):
    """

    entry: Union["ListEntry", None, Unset] = UNSET
    created: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_entry import ListEntry

        entry: Union[None, Unset, dict[str, Any]]
        if isinstance(self.entry, Unset):
            entry = UNSET
        elif isinstance(self.entry, ListEntry):
            entry = self.entry.to_dict()
        else:
            entry = self.entry

        created = self.created

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if entry is not UNSET:
            field_dict["entry"] = entry
        if created is not UNSET:
            field_dict["created"] = created

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_entry import ListEntry

        d = dict(src_dict)

        def _parse_entry(data: object) -> Union["ListEntry", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                entry_type_0 = ListEntry.from_dict(data)

                return entry_type_0
            except:  # noqa: E722
                pass
            return cast(Union["ListEntry", None, Unset], data)

        entry = _parse_entry(d.pop("entry", UNSET))

        created = d.pop("created", UNSET)

        list_entry_result = cls(
            entry=entry,
            created=created,
        )

        list_entry_result.additional_properties = d
        return list_entry_result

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
