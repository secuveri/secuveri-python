from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
    from ..models.workflow_input_video_hours_type_0_days_additional_property_item import (
        WorkflowInputVideoHoursType0DaysAdditionalPropertyItem,
    )


T = TypeVar("T", bound="WorkflowInputVideoHoursType0Days")


@_attrs_define
class WorkflowInputVideoHoursType0Days:
    """mon to sun: up to three non-overlapping {from, to} times as HH:MM."""

    additional_properties: dict[
        str, list["WorkflowInputVideoHoursType0DaysAdditionalPropertyItem"]
    ] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.workflow_input_video_hours_type_0_days_additional_property_item import (
            WorkflowInputVideoHoursType0DaysAdditionalPropertyItem,
        )

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = []
            for additional_property_item_data in prop:
                additional_property_item = additional_property_item_data.to_dict()
                field_dict[prop_name].append(additional_property_item)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workflow_input_video_hours_type_0_days_additional_property_item import (
            WorkflowInputVideoHoursType0DaysAdditionalPropertyItem,
        )

        d = dict(src_dict)
        workflow_input_video_hours_type_0_days = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = []
            _additional_property = prop_dict
            for additional_property_item_data in _additional_property:
                additional_property_item = (
                    WorkflowInputVideoHoursType0DaysAdditionalPropertyItem.from_dict(
                        additional_property_item_data
                    )
                )

                additional_property.append(additional_property_item)

            additional_properties[prop_name] = additional_property

        workflow_input_video_hours_type_0_days.additional_properties = (
            additional_properties
        )
        return workflow_input_video_hours_type_0_days

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(
        self, key: str
    ) -> list["WorkflowInputVideoHoursType0DaysAdditionalPropertyItem"]:
        return self.additional_properties[key]

    def __setitem__(
        self,
        key: str,
        value: list["WorkflowInputVideoHoursType0DaysAdditionalPropertyItem"],
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
