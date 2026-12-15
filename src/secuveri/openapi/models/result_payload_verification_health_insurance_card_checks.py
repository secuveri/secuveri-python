from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.result_payload_verification_health_insurance_card_checks_additional_property import (
    ResultPayloadVerificationHealthInsuranceCardChecksAdditionalProperty,
)


T = TypeVar("T", bound="ResultPayloadVerificationHealthInsuranceCardChecks")


@_attrs_define
class ResultPayloadVerificationHealthInsuranceCardChecks:
    """card_number, insurer, expiry, sides_match, holder_match, tamper: PASS, FAIL, UNREAD or NOT_RUN (holder_match without
    an identity document, tamper while the tamper model only records).

    """

    additional_properties: dict[
        str, ResultPayloadVerificationHealthInsuranceCardChecksAdditionalProperty
    ] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        result_payload_verification_health_insurance_card_checks = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = (
                ResultPayloadVerificationHealthInsuranceCardChecksAdditionalProperty(
                    prop_dict
                )
            )

            additional_properties[prop_name] = additional_property

        result_payload_verification_health_insurance_card_checks.additional_properties = additional_properties
        return result_payload_verification_health_insurance_card_checks

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(
        self, key: str
    ) -> ResultPayloadVerificationHealthInsuranceCardChecksAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(
        self,
        key: str,
        value: ResultPayloadVerificationHealthInsuranceCardChecksAdditionalProperty,
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
