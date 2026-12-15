from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast, Union
from typing import Union


T = TypeVar("T", bound="CreateSessionLocationTargetType0")


@_attrs_define
class CreateSessionLocationTargetType0:
    """Location check: the place the person must be at, such as a delivery address. Needs a workflow with Location Check;
    required when its Require target place option is on. Stored encrypted; the report keeps only the label, radius and
    distance.

        Attributes:
            latitude (float):
            longitude (float):
            radius_m (Union[Unset, int]):  Default: 200.
            label (Union[None, Unset, str]):
    """

    latitude: float
    longitude: float
    radius_m: Union[Unset, int] = 200
    label: Union[None, Unset, str] = UNSET

    def to_dict(self) -> dict[str, Any]:
        latitude = self.latitude

        longitude = self.longitude

        radius_m = self.radius_m

        label: Union[None, Unset, str]
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "latitude": latitude,
                "longitude": longitude,
            }
        )
        if radius_m is not UNSET:
            field_dict["radius_m"] = radius_m
        if label is not UNSET:
            field_dict["label"] = label

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        latitude = d.pop("latitude")

        longitude = d.pop("longitude")

        radius_m = d.pop("radius_m", UNSET)

        def _parse_label(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        label = _parse_label(d.pop("label", UNSET))

        create_session_location_target_type_0 = cls(
            latitude=latitude,
            longitude=longitude,
            radius_m=radius_m,
            label=label,
        )

        return create_session_location_target_type_0
