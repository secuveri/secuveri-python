from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.start_document_verification_files_body_document_type import (
    StartDocumentVerificationFilesBodyDocumentType,
)
from ..models.start_document_verification_files_body_sandbox_outcome import (
    StartDocumentVerificationFilesBodySandboxOutcome,
)
from ..types import File, FileTypes
from ..types import UNSET, Unset
from io import BytesIO
from typing import Union


T = TypeVar("T", bound="StartDocumentVerificationFilesBody")


@_attrs_define
class StartDocumentVerificationFilesBody:
    """
    Attributes:
        country (str): ISO 3166-1 alpha-2 or alpha-3.
        document_type (StartDocumentVerificationFilesBodyDocumentType):
        front (File): JPEG, PNG or WebP, at most 12 MB.
        reference_id (Union[Unset, str]): Your own id, echoed in the answer.
        sandbox_outcome (Union[Unset, StartDocumentVerificationFilesBodySandboxOutcome]): Sandbox keys only: which test
            answer to return. No model runs and nothing is charged.
        back (Union[Unset, File]): Optional.
    """

    country: str
    document_type: StartDocumentVerificationFilesBodyDocumentType
    front: File
    reference_id: Union[Unset, str] = UNSET
    sandbox_outcome: Union[Unset, StartDocumentVerificationFilesBodySandboxOutcome] = (
        UNSET
    )
    back: Union[Unset, File] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        country = self.country

        document_type = self.document_type.value

        front = self.front.to_tuple()

        reference_id = self.reference_id

        sandbox_outcome: Union[Unset, str] = UNSET
        if not isinstance(self.sandbox_outcome, Unset):
            sandbox_outcome = self.sandbox_outcome.value

        back: Union[Unset, FileTypes] = UNSET
        if not isinstance(self.back, Unset):
            back = self.back.to_tuple()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "country": country,
                "document_type": document_type,
                "front": front,
            }
        )
        if reference_id is not UNSET:
            field_dict["reference_id"] = reference_id
        if sandbox_outcome is not UNSET:
            field_dict["sandbox_outcome"] = sandbox_outcome
        if back is not UNSET:
            field_dict["back"] = back

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("country", (None, str(self.country).encode(), "text/plain")))

        files.append(
            (
                "document_type",
                (None, str(self.document_type.value).encode(), "text/plain"),
            )
        )

        files.append(("front", self.front.to_tuple()))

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

        if not isinstance(self.back, Unset):
            files.append(("back", self.back.to_tuple()))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        country = d.pop("country")

        document_type = StartDocumentVerificationFilesBodyDocumentType(
            d.pop("document_type")
        )

        front = File(payload=BytesIO(d.pop("front")))

        reference_id = d.pop("reference_id", UNSET)

        _sandbox_outcome = d.pop("sandbox_outcome", UNSET)
        sandbox_outcome: Union[Unset, StartDocumentVerificationFilesBodySandboxOutcome]
        if isinstance(_sandbox_outcome, Unset):
            sandbox_outcome = UNSET
        else:
            sandbox_outcome = StartDocumentVerificationFilesBodySandboxOutcome(
                _sandbox_outcome
            )

        _back = d.pop("back", UNSET)
        back: Union[Unset, File]
        if isinstance(_back, Unset):
            back = UNSET
        else:
            back = File(payload=BytesIO(_back))

        start_document_verification_files_body = cls(
            country=country,
            document_type=document_type,
            front=front,
            reference_id=reference_id,
            sandbox_outcome=sandbox_outcome,
            back=back,
        )

        start_document_verification_files_body.additional_properties = d
        return start_document_verification_files_body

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
