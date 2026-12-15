from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.estimate_age_files_body_sandbox_outcome import (
    EstimateAgeFilesBodySandboxOutcome,
)
from ..types import File, FileTypes
from ..types import UNSET, Unset
from io import BytesIO
from typing import cast
from typing import Union


T = TypeVar("T", bound="EstimateAgeFilesBody")


@_attrs_define
class EstimateAgeFilesBody:
    """
    Attributes:
        images (list[File]): One to three images of one person (or a single `image` field).
        threshold (Union[Unset, int]):  Default: 18.
        buffer_years (Union[Unset, int]):  Default: 7.
        reference_id (Union[Unset, str]): Your own id, echoed in the answer.
        sandbox_outcome (Union[Unset, EstimateAgeFilesBodySandboxOutcome]): Sandbox keys only: which test answer to
            return. No model runs and nothing is charged.
    """

    images: list[File]
    threshold: Union[Unset, int] = 18
    buffer_years: Union[Unset, int] = 7
    reference_id: Union[Unset, str] = UNSET
    sandbox_outcome: Union[Unset, EstimateAgeFilesBodySandboxOutcome] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        images = []
        for images_item_data in self.images:
            images_item = images_item_data.to_tuple()

            images.append(images_item)

        threshold = self.threshold

        buffer_years = self.buffer_years

        reference_id = self.reference_id

        sandbox_outcome: Union[Unset, str] = UNSET
        if not isinstance(self.sandbox_outcome, Unset):
            sandbox_outcome = self.sandbox_outcome.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "images": images,
            }
        )
        if threshold is not UNSET:
            field_dict["threshold"] = threshold
        if buffer_years is not UNSET:
            field_dict["buffer_years"] = buffer_years
        if reference_id is not UNSET:
            field_dict["reference_id"] = reference_id
        if sandbox_outcome is not UNSET:
            field_dict["sandbox_outcome"] = sandbox_outcome

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        for images_item_element in self.images:
            files.append(("images", images_item_element.to_tuple()))

        if not isinstance(self.threshold, Unset):
            files.append(
                ("threshold", (None, str(self.threshold).encode(), "text/plain"))
            )

        if not isinstance(self.buffer_years, Unset):
            files.append(
                ("buffer_years", (None, str(self.buffer_years).encode(), "text/plain"))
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
        images = []
        _images = d.pop("images")
        for images_item_data in _images:
            images_item = File(payload=BytesIO(images_item_data))

            images.append(images_item)

        threshold = d.pop("threshold", UNSET)

        buffer_years = d.pop("buffer_years", UNSET)

        reference_id = d.pop("reference_id", UNSET)

        _sandbox_outcome = d.pop("sandbox_outcome", UNSET)
        sandbox_outcome: Union[Unset, EstimateAgeFilesBodySandboxOutcome]
        if isinstance(_sandbox_outcome, Unset):
            sandbox_outcome = UNSET
        else:
            sandbox_outcome = EstimateAgeFilesBodySandboxOutcome(_sandbox_outcome)

        estimate_age_files_body = cls(
            images=images,
            threshold=threshold,
            buffer_years=buffer_years,
            reference_id=reference_id,
            sandbox_outcome=sandbox_outcome,
        )

        estimate_age_files_body.additional_properties = d
        return estimate_age_files_body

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
