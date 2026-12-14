from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast, Union
from typing import Union


T = TypeVar("T", bound="ResultPayloadVerificationLocationCheckTargetType0")


@_attrs_define
class ResultPayloadVerificationLocationCheckTargetType0:
    """
    Attributes:
        radius_m (Union[Unset, int]):
        distance_m (Union[Unset, int]): Rounded to 10 m.
        inside (Union[None, Unset, bool]): null when the reading's accuracy reaches across the radius.
    """

    radius_m: Union[Unset, int] = UNSET
    distance_m: Union[Unset, int] = UNSET
    inside: Union[None, Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        radius_m = self.radius_m

        distance_m = self.distance_m

        inside: Union[None, Unset, bool]
        if isinstance(self.inside, Unset):
            inside = UNSET
        else:
            inside = self.inside

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if radius_m is not UNSET:
            field_dict["radius_m"] = radius_m
        if distance_m is not UNSET:
            field_dict["distance_m"] = distance_m
        if inside is not UNSET:
            field_dict["inside"] = inside

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        radius_m = d.pop("radius_m", UNSET)

        distance_m = d.pop("distance_m", UNSET)

        def _parse_inside(data: object) -> Union[None, Unset, bool]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, bool], data)

        inside = _parse_inside(d.pop("inside", UNSET))

        result_payload_verification_location_check_target_type_0 = cls(
            radius_m=radius_m,
            distance_m=distance_m,
            inside=inside,
        )

        result_payload_verification_location_check_target_type_0.additional_properties = d
        return result_payload_verification_location_check_target_type_0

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
