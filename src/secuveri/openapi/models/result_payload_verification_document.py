from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.result_payload_verification_document_outcome_type_1 import (
    ResultPayloadVerificationDocumentOutcomeType1,
)
from ..models.result_payload_verification_document_outcome_type_2_type_1 import (
    ResultPayloadVerificationDocumentOutcomeType2Type1,
)
from ..models.result_payload_verification_document_outcome_type_3_type_1 import (
    ResultPayloadVerificationDocumentOutcomeType3Type1,
)
from ..types import UNSET, Unset
from typing import cast, Union
from typing import Union


T = TypeVar("T", bound="ResultPayloadVerificationDocument")


@_attrs_define
class ResultPayloadVerificationDocument:
    """
    Attributes:
        type_ (Union[None, Unset, str]):
        country (Union[None, Unset, str]):
        chip_verified (Union[Unset, bool]):
        outcome (Union[None, ResultPayloadVerificationDocumentOutcomeType1,
            ResultPayloadVerificationDocumentOutcomeType2Type1, ResultPayloadVerificationDocumentOutcomeType3Type1, Unset]):
            Why the document was rejected; null otherwise.
    """

    type_: Union[None, Unset, str] = UNSET
    country: Union[None, Unset, str] = UNSET
    chip_verified: Union[Unset, bool] = UNSET
    outcome: Union[
        None,
        ResultPayloadVerificationDocumentOutcomeType1,
        ResultPayloadVerificationDocumentOutcomeType2Type1,
        ResultPayloadVerificationDocumentOutcomeType3Type1,
        Unset,
    ] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: Union[None, Unset, str]
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        country: Union[None, Unset, str]
        if isinstance(self.country, Unset):
            country = UNSET
        else:
            country = self.country

        chip_verified = self.chip_verified

        outcome: Union[None, Unset, str]
        if isinstance(self.outcome, Unset):
            outcome = UNSET
        elif isinstance(self.outcome, ResultPayloadVerificationDocumentOutcomeType1):
            outcome = self.outcome.value
        elif isinstance(
            self.outcome, ResultPayloadVerificationDocumentOutcomeType2Type1
        ):
            outcome = self.outcome.value
        elif isinstance(
            self.outcome, ResultPayloadVerificationDocumentOutcomeType3Type1
        ):
            outcome = self.outcome.value
        else:
            outcome = self.outcome

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if country is not UNSET:
            field_dict["country"] = country
        if chip_verified is not UNSET:
            field_dict["chip_verified"] = chip_verified
        if outcome is not UNSET:
            field_dict["outcome"] = outcome

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_type_(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_country(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        country = _parse_country(d.pop("country", UNSET))

        chip_verified = d.pop("chip_verified", UNSET)

        def _parse_outcome(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationDocumentOutcomeType1,
            ResultPayloadVerificationDocumentOutcomeType2Type1,
            ResultPayloadVerificationDocumentOutcomeType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_1 = ResultPayloadVerificationDocumentOutcomeType1(data)

                return outcome_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_2_type_1 = (
                    ResultPayloadVerificationDocumentOutcomeType2Type1(data)
                )

                return outcome_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_3_type_1 = (
                    ResultPayloadVerificationDocumentOutcomeType3Type1(data)
                )

                return outcome_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationDocumentOutcomeType1,
                    ResultPayloadVerificationDocumentOutcomeType2Type1,
                    ResultPayloadVerificationDocumentOutcomeType3Type1,
                    Unset,
                ],
                data,
            )

        outcome = _parse_outcome(d.pop("outcome", UNSET))

        result_payload_verification_document = cls(
            type_=type_,
            country=country,
            chip_verified=chip_verified,
            outcome=outcome,
        )

        result_payload_verification_document.additional_properties = d
        return result_payload_verification_document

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
