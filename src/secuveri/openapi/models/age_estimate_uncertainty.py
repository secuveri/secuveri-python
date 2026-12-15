from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast, Union
from typing import Union


T = TypeVar("T", bound="AgeEstimateUncertainty")


@_attrs_define
class AgeEstimateUncertainty:
    """
    Attributes:
        buffer_years (Union[Unset, int]):
        frames_used (Union[Unset, int]):
        spread_years (Union[None, Unset, float]): How far estimates over several images differ; not an error bound.
    """

    buffer_years: Union[Unset, int] = UNSET
    frames_used: Union[Unset, int] = UNSET
    spread_years: Union[None, Unset, float] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        buffer_years = self.buffer_years

        frames_used = self.frames_used

        spread_years: Union[None, Unset, float]
        if isinstance(self.spread_years, Unset):
            spread_years = UNSET
        else:
            spread_years = self.spread_years

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if buffer_years is not UNSET:
            field_dict["buffer_years"] = buffer_years
        if frames_used is not UNSET:
            field_dict["frames_used"] = frames_used
        if spread_years is not UNSET:
            field_dict["spread_years"] = spread_years

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        buffer_years = d.pop("buffer_years", UNSET)

        frames_used = d.pop("frames_used", UNSET)

        def _parse_spread_years(data: object) -> Union[None, Unset, float]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, float], data)

        spread_years = _parse_spread_years(d.pop("spread_years", UNSET))

        age_estimate_uncertainty = cls(
            buffer_years=buffer_years,
            frames_used=frames_used,
            spread_years=spread_years,
        )

        age_estimate_uncertainty.additional_properties = d
        return age_estimate_uncertainty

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
