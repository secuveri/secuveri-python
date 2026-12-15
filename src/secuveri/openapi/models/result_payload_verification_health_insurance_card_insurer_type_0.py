from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast, Union
from typing import Union


T = TypeVar("T", bound="ResultPayloadVerificationHealthInsuranceCardInsurerType0")


@_attrs_define
class ResultPayloadVerificationHealthInsuranceCardInsurerType0:
    """
    Attributes:
        bag_number (Union[Unset, str]):
        name (Union[None, Unset, str]):
        registered (Union[Unset, bool]):
    """

    bag_number: Union[Unset, str] = UNSET
    name: Union[None, Unset, str] = UNSET
    registered: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bag_number = self.bag_number

        name: Union[None, Unset, str]
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        registered = self.registered

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bag_number is not UNSET:
            field_dict["bag_number"] = bag_number
        if name is not UNSET:
            field_dict["name"] = name
        if registered is not UNSET:
            field_dict["registered"] = registered

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bag_number = d.pop("bag_number", UNSET)

        def _parse_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        name = _parse_name(d.pop("name", UNSET))

        registered = d.pop("registered", UNSET)

        result_payload_verification_health_insurance_card_insurer_type_0 = cls(
            bag_number=bag_number,
            name=name,
            registered=registered,
        )

        result_payload_verification_health_insurance_card_insurer_type_0.additional_properties = d
        return result_payload_verification_health_insurance_card_insurer_type_0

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
