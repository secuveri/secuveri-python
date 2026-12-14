from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.finma_record_requirements_item_outcome import (
    FinmaRecordRequirementsItemOutcome,
)
from ..types import UNSET, Unset
from typing import Union


T = TypeVar("T", bound="FinmaRecordRequirementsItem")


@_attrs_define
class FinmaRecordRequirementsItem:
    """
    Attributes:
        rz (Union[Unset, str]):
        requirement (Union[Unset, str]):
        evidence (Union[Unset, str]):
        outcome (Union[Unset, FinmaRecordRequirementsItemOutcome]):
    """

    rz: Union[Unset, str] = UNSET
    requirement: Union[Unset, str] = UNSET
    evidence: Union[Unset, str] = UNSET
    outcome: Union[Unset, FinmaRecordRequirementsItemOutcome] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rz = self.rz

        requirement = self.requirement

        evidence = self.evidence

        outcome: Union[Unset, str] = UNSET
        if not isinstance(self.outcome, Unset):
            outcome = self.outcome.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if rz is not UNSET:
            field_dict["rz"] = rz
        if requirement is not UNSET:
            field_dict["requirement"] = requirement
        if evidence is not UNSET:
            field_dict["evidence"] = evidence
        if outcome is not UNSET:
            field_dict["outcome"] = outcome

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        rz = d.pop("rz", UNSET)

        requirement = d.pop("requirement", UNSET)

        evidence = d.pop("evidence", UNSET)

        _outcome = d.pop("outcome", UNSET)
        outcome: Union[Unset, FinmaRecordRequirementsItemOutcome]
        if isinstance(_outcome, Unset):
            outcome = UNSET
        else:
            outcome = FinmaRecordRequirementsItemOutcome(_outcome)

        finma_record_requirements_item = cls(
            rz=rz,
            requirement=requirement,
            evidence=evidence,
            outcome=outcome,
        )

        finma_record_requirements_item.additional_properties = d
        return finma_record_requirements_item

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
