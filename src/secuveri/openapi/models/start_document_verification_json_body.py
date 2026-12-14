from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.start_document_verification_json_body_document_type import (
    StartDocumentVerificationJsonBodyDocumentType,
)
from ..models.start_document_verification_json_body_sandbox_outcome import (
    StartDocumentVerificationJsonBodySandboxOutcome,
)
from ..types import UNSET, Unset
from typing import Union


T = TypeVar("T", bound="StartDocumentVerificationJsonBody")


@_attrs_define
class StartDocumentVerificationJsonBody:
    """
    Attributes:
        country (str): ISO 3166-1 alpha-2 or alpha-3.
        document_type (StartDocumentVerificationJsonBodyDocumentType):
        front (str): JPEG, PNG or WebP, at most 12 MB.
        reference_id (Union[Unset, str]): Your own id, echoed in the answer.
        sandbox_outcome (Union[Unset, StartDocumentVerificationJsonBodySandboxOutcome]): Sandbox keys only: which test
            answer to return. No model runs and nothing is charged.
        back (Union[Unset, str]): Optional.
    """

    country: str
    document_type: StartDocumentVerificationJsonBodyDocumentType
    front: str
    reference_id: Union[Unset, str] = UNSET
    sandbox_outcome: Union[Unset, StartDocumentVerificationJsonBodySandboxOutcome] = (
        UNSET
    )
    back: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        country = self.country

        document_type = self.document_type.value

        front = self.front

        reference_id = self.reference_id

        sandbox_outcome: Union[Unset, str] = UNSET
        if not isinstance(self.sandbox_outcome, Unset):
            sandbox_outcome = self.sandbox_outcome.value

        back = self.back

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

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        country = d.pop("country")

        document_type = StartDocumentVerificationJsonBodyDocumentType(
            d.pop("document_type")
        )

        front = d.pop("front")

        reference_id = d.pop("reference_id", UNSET)

        _sandbox_outcome = d.pop("sandbox_outcome", UNSET)
        sandbox_outcome: Union[Unset, StartDocumentVerificationJsonBodySandboxOutcome]
        if isinstance(_sandbox_outcome, Unset):
            sandbox_outcome = UNSET
        else:
            sandbox_outcome = StartDocumentVerificationJsonBodySandboxOutcome(
                _sandbox_outcome
            )

        back = d.pop("back", UNSET)

        start_document_verification_json_body = cls(
            country=country,
            document_type=document_type,
            front=front,
            reference_id=reference_id,
            sandbox_outcome=sandbox_outcome,
            back=back,
        )

        start_document_verification_json_body.additional_properties = d
        return start_document_verification_json_body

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
