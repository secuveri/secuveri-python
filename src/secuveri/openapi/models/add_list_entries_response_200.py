from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
    from ..models.add_list_entries_response_200_results_item import (
        AddListEntriesResponse200ResultsItem,
    )


T = TypeVar("T", bound="AddListEntriesResponse200")


@_attrs_define
class AddListEntriesResponse200:
    """
    Attributes:
        created (Union[Unset, int]):
        reactivated (Union[Unset, int]):
        existing (Union[Unset, int]):
        invalid (Union[Unset, int]): Invalid entries and repeats.
        results (Union[Unset, list['AddListEntriesResponse200ResultsItem']]):
    """

    created: Union[Unset, int] = UNSET
    reactivated: Union[Unset, int] = UNSET
    existing: Union[Unset, int] = UNSET
    invalid: Union[Unset, int] = UNSET
    results: Union[Unset, list["AddListEntriesResponse200ResultsItem"]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.add_list_entries_response_200_results_item import (
            AddListEntriesResponse200ResultsItem,
        )

        created = self.created

        reactivated = self.reactivated

        existing = self.existing

        invalid = self.invalid

        results: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.results, Unset):
            results = []
            for results_item_data in self.results:
                results_item = results_item_data.to_dict()
                results.append(results_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created is not UNSET:
            field_dict["created"] = created
        if reactivated is not UNSET:
            field_dict["reactivated"] = reactivated
        if existing is not UNSET:
            field_dict["existing"] = existing
        if invalid is not UNSET:
            field_dict["invalid"] = invalid
        if results is not UNSET:
            field_dict["results"] = results

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.add_list_entries_response_200_results_item import (
            AddListEntriesResponse200ResultsItem,
        )

        d = dict(src_dict)
        created = d.pop("created", UNSET)

        reactivated = d.pop("reactivated", UNSET)

        existing = d.pop("existing", UNSET)

        invalid = d.pop("invalid", UNSET)

        results = []
        _results = d.pop("results", UNSET)
        for results_item_data in _results or []:
            results_item = AddListEntriesResponse200ResultsItem.from_dict(
                results_item_data
            )

            results.append(results_item)

        add_list_entries_response_200 = cls(
            created=created,
            reactivated=reactivated,
            existing=existing,
            invalid=invalid,
            results=results,
        )

        add_list_entries_response_200.additional_properties = d
        return add_list_entries_response_200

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
