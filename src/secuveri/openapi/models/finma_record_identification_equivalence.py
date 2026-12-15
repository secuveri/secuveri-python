from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.finma_record_identification_equivalence_result import (
    FinmaRecordIdentificationEquivalenceResult,
)
from ..types import UNSET, Unset
from typing import cast
from typing import Union


T = TypeVar("T", bound="FinmaRecordIdentificationEquivalence")


@_attrs_define
class FinmaRecordIdentificationEquivalence:
    """in_person only when the verification was approved with every requirement met. Otherwise simple_copy: not equivalent
    to identification in person (Rz 28/30). pending while there is no final decision.

        Attributes:
            result (Union[Unset, FinmaRecordIdentificationEquivalenceResult]):
            summary (Union[Unset, str]):
            unmet (Union[Unset, list[str]]): Margin numbers not met or still to review.
    """

    result: Union[Unset, FinmaRecordIdentificationEquivalenceResult] = UNSET
    summary: Union[Unset, str] = UNSET
    unmet: Union[Unset, list[str]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result: Union[Unset, str] = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.value

        summary = self.summary

        unmet: Union[Unset, list[str]] = UNSET
        if not isinstance(self.unmet, Unset):
            unmet = self.unmet

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if result is not UNSET:
            field_dict["result"] = result
        if summary is not UNSET:
            field_dict["summary"] = summary
        if unmet is not UNSET:
            field_dict["unmet"] = unmet

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _result = d.pop("result", UNSET)
        result: Union[Unset, FinmaRecordIdentificationEquivalenceResult]
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = FinmaRecordIdentificationEquivalenceResult(_result)

        summary = d.pop("summary", UNSET)

        unmet = cast(list[str], d.pop("unmet", UNSET))

        finma_record_identification_equivalence = cls(
            result=result,
            summary=summary,
            unmet=unmet,
        )

        finma_record_identification_equivalence.additional_properties = d
        return finma_record_identification_equivalence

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
