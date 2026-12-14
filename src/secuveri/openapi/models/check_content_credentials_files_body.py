from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.check_content_credentials_files_body_sandbox_outcome import (
    CheckContentCredentialsFilesBodySandboxOutcome,
)
from ..types import File, FileTypes
from ..types import UNSET, Unset
from io import BytesIO
from typing import Union


T = TypeVar("T", bound="CheckContentCredentialsFilesBody")


@_attrs_define
class CheckContentCredentialsFilesBody:
    """
    Attributes:
        file (File): JPEG, PNG, WebP, HEIC, HEIF or AVIF, at most 20 MB.
        reference_id (Union[Unset, str]): Your own id, echoed in the answer.
        sandbox_outcome (Union[Unset, CheckContentCredentialsFilesBodySandboxOutcome]): Sandbox keys only: which test
            answer to return. No model runs and nothing is charged.
    """

    file: File
    reference_id: Union[Unset, str] = UNSET
    sandbox_outcome: Union[Unset, CheckContentCredentialsFilesBodySandboxOutcome] = (
        UNSET
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file = self.file.to_tuple()

        reference_id = self.reference_id

        sandbox_outcome: Union[Unset, str] = UNSET
        if not isinstance(self.sandbox_outcome, Unset):
            sandbox_outcome = self.sandbox_outcome.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "file": file,
            }
        )
        if reference_id is not UNSET:
            field_dict["reference_id"] = reference_id
        if sandbox_outcome is not UNSET:
            field_dict["sandbox_outcome"] = sandbox_outcome

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("file", self.file.to_tuple()))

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
        file = File(payload=BytesIO(d.pop("file")))

        reference_id = d.pop("reference_id", UNSET)

        _sandbox_outcome = d.pop("sandbox_outcome", UNSET)
        sandbox_outcome: Union[Unset, CheckContentCredentialsFilesBodySandboxOutcome]
        if isinstance(_sandbox_outcome, Unset):
            sandbox_outcome = UNSET
        else:
            sandbox_outcome = CheckContentCredentialsFilesBodySandboxOutcome(
                _sandbox_outcome
            )

        check_content_credentials_files_body = cls(
            file=file,
            reference_id=reference_id,
            sandbox_outcome=sandbox_outcome,
        )

        check_content_credentials_files_body.additional_properties = d
        return check_content_credentials_files_body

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
