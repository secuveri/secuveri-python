from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.result_payload_verification_location_check_state import (
    ResultPayloadVerificationLocationCheckState,
)
from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
    from ..models.result_payload_verification_location_check_target_type_0 import (
        ResultPayloadVerificationLocationCheckTargetType0,
    )


T = TypeVar("T", bound="ResultPayloadVerificationLocationCheck")


@_attrs_define
class ResultPayloadVerificationLocationCheck:
    """Present when the workflow has Location Check: the decision, without the area or the reading.

    Attributes:
        state (Union[Unset, ResultPayloadVerificationLocationCheckState]):
        reasons (Union[Unset, list[str]]): LOCATION_MISMATCH, LOCATION_NOT_SHARED (these decline by default),
            LOCATION_UNCERTAIN, LOCATION_ANONYMOUS_NETWORK, LOCATION_IP_MISMATCH, LOCATION_TIMEZONE_MISMATCH.
        shared (Union[Unset, bool]): False when the person did not share a location.
        country (Union[None, Unset, str]): ISO 3166-1 alpha-2; null at sea or in a disputed area.
        country_certain (Union[Unset, bool]): No other country within the reading's accuracy.
        possible_countries (Union[Unset, list[str]]):
        target (Union['ResultPayloadVerificationLocationCheckTargetType0', None, Unset]):
    """

    state: Union[Unset, ResultPayloadVerificationLocationCheckState] = UNSET
    reasons: Union[Unset, list[str]] = UNSET
    shared: Union[Unset, bool] = UNSET
    country: Union[None, Unset, str] = UNSET
    country_certain: Union[Unset, bool] = UNSET
    possible_countries: Union[Unset, list[str]] = UNSET
    target: Union["ResultPayloadVerificationLocationCheckTargetType0", None, Unset] = (
        UNSET
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.result_payload_verification_location_check_target_type_0 import (
            ResultPayloadVerificationLocationCheckTargetType0,
        )

        state: Union[Unset, str] = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        reasons: Union[Unset, list[str]] = UNSET
        if not isinstance(self.reasons, Unset):
            reasons = self.reasons

        shared = self.shared

        country: Union[None, Unset, str]
        if isinstance(self.country, Unset):
            country = UNSET
        else:
            country = self.country

        country_certain = self.country_certain

        possible_countries: Union[Unset, list[str]] = UNSET
        if not isinstance(self.possible_countries, Unset):
            possible_countries = self.possible_countries

        target: Union[None, Unset, dict[str, Any]]
        if isinstance(self.target, Unset):
            target = UNSET
        elif isinstance(self.target, ResultPayloadVerificationLocationCheckTargetType0):
            target = self.target.to_dict()
        else:
            target = self.target

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if state is not UNSET:
            field_dict["state"] = state
        if reasons is not UNSET:
            field_dict["reasons"] = reasons
        if shared is not UNSET:
            field_dict["shared"] = shared
        if country is not UNSET:
            field_dict["country"] = country
        if country_certain is not UNSET:
            field_dict["country_certain"] = country_certain
        if possible_countries is not UNSET:
            field_dict["possible_countries"] = possible_countries
        if target is not UNSET:
            field_dict["target"] = target

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.result_payload_verification_location_check_target_type_0 import (
            ResultPayloadVerificationLocationCheckTargetType0,
        )

        d = dict(src_dict)
        _state = d.pop("state", UNSET)
        state: Union[Unset, ResultPayloadVerificationLocationCheckState]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = ResultPayloadVerificationLocationCheckState(_state)

        reasons = cast(list[str], d.pop("reasons", UNSET))

        shared = d.pop("shared", UNSET)

        def _parse_country(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        country = _parse_country(d.pop("country", UNSET))

        country_certain = d.pop("country_certain", UNSET)

        possible_countries = cast(list[str], d.pop("possible_countries", UNSET))

        def _parse_target(
            data: object,
        ) -> Union["ResultPayloadVerificationLocationCheckTargetType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                target_type_0 = (
                    ResultPayloadVerificationLocationCheckTargetType0.from_dict(data)
                )

                return target_type_0
            except:  # noqa: E722
                pass
            return cast(
                Union["ResultPayloadVerificationLocationCheckTargetType0", None, Unset],
                data,
            )

        target = _parse_target(d.pop("target", UNSET))

        result_payload_verification_location_check = cls(
            state=state,
            reasons=reasons,
            shared=shared,
            country=country,
            country_certain=country_certain,
            possible_countries=possible_countries,
            target=target,
        )

        result_payload_verification_location_check.additional_properties = d
        return result_payload_verification_location_check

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
