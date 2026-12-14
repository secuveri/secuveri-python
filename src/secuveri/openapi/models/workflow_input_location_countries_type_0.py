from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.workflow_input_location_countries_type_0_mode import (
    WorkflowInputLocationCountriesType0Mode,
)
from ..types import UNSET, Unset
from typing import cast
from typing import Union


T = TypeVar("T", bound="WorkflowInputLocationCountriesType0")


@_attrs_define
class WorkflowInputLocationCountriesType0:
    """Location check: the countries the device's location must (allow) or must not (block) be in. Needs location-check.

    Attributes:
        mode (Union[Unset, WorkflowInputLocationCountriesType0Mode]):
        countries (Union[Unset, list[str]]):
    """

    mode: Union[Unset, WorkflowInputLocationCountriesType0Mode] = UNSET
    countries: Union[Unset, list[str]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mode: Union[Unset, str] = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        countries: Union[Unset, list[str]] = UNSET
        if not isinstance(self.countries, Unset):
            countries = self.countries

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if mode is not UNSET:
            field_dict["mode"] = mode
        if countries is not UNSET:
            field_dict["countries"] = countries

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _mode = d.pop("mode", UNSET)
        mode: Union[Unset, WorkflowInputLocationCountriesType0Mode]
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = WorkflowInputLocationCountriesType0Mode(_mode)

        countries = cast(list[str], d.pop("countries", UNSET))

        workflow_input_location_countries_type_0 = cls(
            mode=mode,
            countries=countries,
        )

        workflow_input_location_countries_type_0.additional_properties = d
        return workflow_input_location_countries_type_0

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
