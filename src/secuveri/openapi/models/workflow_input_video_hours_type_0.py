from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import Union
import datetime

if TYPE_CHECKING:
    from ..models.workflow_input_video_hours_type_0_days import (
        WorkflowInputVideoHoursType0Days,
    )


T = TypeVar("T", bound="WorkflowInputVideoHoursType0")


@_attrs_define
class WorkflowInputVideoHoursType0:
    """Video identification office hours; null: calls at any time. Needs video-identification.

    Attributes:
        time_zone (Union[Unset, str]): IANA time zone, such as Europe/Zurich.
        days (Union[Unset, WorkflowInputVideoHoursType0Days]): mon to sun: up to three non-overlapping {from, to} times
            as HH:MM.
        closed_dates (Union[Unset, list[datetime.date]]):
    """

    time_zone: Union[Unset, str] = UNSET
    days: Union[Unset, "WorkflowInputVideoHoursType0Days"] = UNSET
    closed_dates: Union[Unset, list[datetime.date]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.workflow_input_video_hours_type_0_days import (
            WorkflowInputVideoHoursType0Days,
        )

        time_zone = self.time_zone

        days: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.days, Unset):
            days = self.days.to_dict()

        closed_dates: Union[Unset, list[str]] = UNSET
        if not isinstance(self.closed_dates, Unset):
            closed_dates = []
            for closed_dates_item_data in self.closed_dates:
                closed_dates_item = closed_dates_item_data.isoformat()
                closed_dates.append(closed_dates_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if time_zone is not UNSET:
            field_dict["time_zone"] = time_zone
        if days is not UNSET:
            field_dict["days"] = days
        if closed_dates is not UNSET:
            field_dict["closed_dates"] = closed_dates

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workflow_input_video_hours_type_0_days import (
            WorkflowInputVideoHoursType0Days,
        )

        d = dict(src_dict)
        time_zone = d.pop("time_zone", UNSET)

        _days = d.pop("days", UNSET)
        days: Union[Unset, WorkflowInputVideoHoursType0Days]
        if isinstance(_days, Unset):
            days = UNSET
        else:
            days = WorkflowInputVideoHoursType0Days.from_dict(_days)

        closed_dates = []
        _closed_dates = d.pop("closed_dates", UNSET)
        for closed_dates_item_data in _closed_dates or []:
            closed_dates_item = isoparse(closed_dates_item_data).date()

            closed_dates.append(closed_dates_item)

        workflow_input_video_hours_type_0 = cls(
            time_zone=time_zone,
            days=days,
            closed_dates=closed_dates,
        )

        workflow_input_video_hours_type_0.additional_properties = d
        return workflow_input_video_hours_type_0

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
