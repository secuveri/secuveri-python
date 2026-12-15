from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union


T = TypeVar("T", bound="WorkflowCatalogCountriesType0Item")


@_attrs_define
class WorkflowCatalogCountriesType0Item:
    """
    Attributes:
        country (Union[Unset, str]): Three-letter lowercase code, as in document_rules.
        name (Union[Unset, str]):
        documents (Union[Unset, list[str]]):
        choices (Union[Unset, list[str]]): document_type:choice_id
        chip (Union[Unset, list[str]]): Document types with a readable chip.
    """

    country: Union[Unset, str] = UNSET
    name: Union[Unset, str] = UNSET
    documents: Union[Unset, list[str]] = UNSET
    choices: Union[Unset, list[str]] = UNSET
    chip: Union[Unset, list[str]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        country = self.country

        name = self.name

        documents: Union[Unset, list[str]] = UNSET
        if not isinstance(self.documents, Unset):
            documents = self.documents

        choices: Union[Unset, list[str]] = UNSET
        if not isinstance(self.choices, Unset):
            choices = self.choices

        chip: Union[Unset, list[str]] = UNSET
        if not isinstance(self.chip, Unset):
            chip = self.chip

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if country is not UNSET:
            field_dict["country"] = country
        if name is not UNSET:
            field_dict["name"] = name
        if documents is not UNSET:
            field_dict["documents"] = documents
        if choices is not UNSET:
            field_dict["choices"] = choices
        if chip is not UNSET:
            field_dict["chip"] = chip

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        country = d.pop("country", UNSET)

        name = d.pop("name", UNSET)

        documents = cast(list[str], d.pop("documents", UNSET))

        choices = cast(list[str], d.pop("choices", UNSET))

        chip = cast(list[str], d.pop("chip", UNSET))

        workflow_catalog_countries_type_0_item = cls(
            country=country,
            name=name,
            documents=documents,
            choices=choices,
            chip=chip,
        )

        workflow_catalog_countries_type_0_item.additional_properties = d
        return workflow_catalog_countries_type_0_item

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
