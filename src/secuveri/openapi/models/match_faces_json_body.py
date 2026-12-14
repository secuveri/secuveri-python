from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.match_faces_json_body_sandbox_outcome import (
    MatchFacesJsonBodySandboxOutcome,
)
from ..types import UNSET, Unset
from typing import Union


T = TypeVar("T", bound="MatchFacesJsonBody")


@_attrs_define
class MatchFacesJsonBody:
    """
    Attributes:
        selfie (str): JPEG, PNG or WebP, at most 10 MB.
        reference (str): The trusted portrait (document photo or chip image).
        threshold (Union[Unset, float]):  Default: 0.5.
        reference_id (Union[Unset, str]): Your own id, echoed in the answer.
        sandbox_outcome (Union[Unset, MatchFacesJsonBodySandboxOutcome]): Sandbox keys only: which test answer to
            return. No model runs and nothing is charged.
    """

    selfie: str
    reference: str
    threshold: Union[Unset, float] = 0.5
    reference_id: Union[Unset, str] = UNSET
    sandbox_outcome: Union[Unset, MatchFacesJsonBodySandboxOutcome] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        selfie = self.selfie

        reference = self.reference

        threshold = self.threshold

        reference_id = self.reference_id

        sandbox_outcome: Union[Unset, str] = UNSET
        if not isinstance(self.sandbox_outcome, Unset):
            sandbox_outcome = self.sandbox_outcome.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "selfie": selfie,
                "reference": reference,
            }
        )
        if threshold is not UNSET:
            field_dict["threshold"] = threshold
        if reference_id is not UNSET:
            field_dict["reference_id"] = reference_id
        if sandbox_outcome is not UNSET:
            field_dict["sandbox_outcome"] = sandbox_outcome

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        selfie = d.pop("selfie")

        reference = d.pop("reference")

        threshold = d.pop("threshold", UNSET)

        reference_id = d.pop("reference_id", UNSET)

        _sandbox_outcome = d.pop("sandbox_outcome", UNSET)
        sandbox_outcome: Union[Unset, MatchFacesJsonBodySandboxOutcome]
        if isinstance(_sandbox_outcome, Unset):
            sandbox_outcome = UNSET
        else:
            sandbox_outcome = MatchFacesJsonBodySandboxOutcome(_sandbox_outcome)

        match_faces_json_body = cls(
            selfie=selfie,
            reference=reference,
            threshold=threshold,
            reference_id=reference_id,
            sandbox_outcome=sandbox_outcome,
        )

        match_faces_json_body.additional_properties = d
        return match_faces_json_body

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
