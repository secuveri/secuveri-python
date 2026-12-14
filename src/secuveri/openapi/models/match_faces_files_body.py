from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.match_faces_files_body_sandbox_outcome import (
    MatchFacesFilesBodySandboxOutcome,
)
from ..types import File, FileTypes
from ..types import UNSET, Unset
from io import BytesIO
from typing import Union


T = TypeVar("T", bound="MatchFacesFilesBody")


@_attrs_define
class MatchFacesFilesBody:
    """
    Attributes:
        selfie (File): JPEG, PNG or WebP, at most 10 MB.
        reference (File): The trusted portrait (document photo or chip image).
        threshold (Union[Unset, float]):  Default: 0.5.
        reference_id (Union[Unset, str]): Your own id, echoed in the answer.
        sandbox_outcome (Union[Unset, MatchFacesFilesBodySandboxOutcome]): Sandbox keys only: which test answer to
            return. No model runs and nothing is charged.
    """

    selfie: File
    reference: File
    threshold: Union[Unset, float] = 0.5
    reference_id: Union[Unset, str] = UNSET
    sandbox_outcome: Union[Unset, MatchFacesFilesBodySandboxOutcome] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        selfie = self.selfie.to_tuple()

        reference = self.reference.to_tuple()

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

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("selfie", self.selfie.to_tuple()))

        files.append(("reference", self.reference.to_tuple()))

        if not isinstance(self.threshold, Unset):
            files.append(
                ("threshold", (None, str(self.threshold).encode(), "text/plain"))
            )

        if not isinstance(self.reference_id, Unset):
            files.append(
                ("reference_id", (None, str(self.reference_id).encode(), "text/plain"))
            )

        if not isinstance(self.sandbox_outcome, Unset):
            files.append(
                (
                    "sandbox_outcome",
                    (None, str(self.sandbox_outcome.value).encode(), "text/plain"),
                )
            )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        selfie = File(payload=BytesIO(d.pop("selfie")))

        reference = File(payload=BytesIO(d.pop("reference")))

        threshold = d.pop("threshold", UNSET)

        reference_id = d.pop("reference_id", UNSET)

        _sandbox_outcome = d.pop("sandbox_outcome", UNSET)
        sandbox_outcome: Union[Unset, MatchFacesFilesBodySandboxOutcome]
        if isinstance(_sandbox_outcome, Unset):
            sandbox_outcome = UNSET
        else:
            sandbox_outcome = MatchFacesFilesBodySandboxOutcome(_sandbox_outcome)

        match_faces_files_body = cls(
            selfie=selfie,
            reference=reference,
            threshold=threshold,
            reference_id=reference_id,
            sandbox_outcome=sandbox_outcome,
        )

        match_faces_files_body.additional_properties = d
        return match_faces_files_body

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
