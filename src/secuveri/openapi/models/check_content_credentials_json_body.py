from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.check_content_credentials_json_body_sandbox_outcome import (
    CheckContentCredentialsJsonBodySandboxOutcome,
)
from ..types import UNSET, Unset
from typing import Union


T = TypeVar("T", bound="CheckContentCredentialsJsonBody")


@_attrs_define
class CheckContentCredentialsJsonBody:
    """
    Attributes:
        file (str): JPEG, PNG, WebP, HEIC, HEIF or AVIF, at most 20 MB.
        reference_id (Union[Unset, str]): Your own id, echoed in the answer.
        sandbox_outcome (Union[Unset, CheckContentCredentialsJsonBodySandboxOutcome]): Sandbox keys only: which test
            answer to return. No model runs and nothing is charged.
    """

    file: str
    reference_id: Union[Unset, str] = UNSET
    sandbox_outcome: Union[Unset, CheckContentCredentialsJsonBodySandboxOutcome] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file = self.file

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

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file = d.pop("file")

        reference_id = d.pop("reference_id", UNSET)

        _sandbox_outcome = d.pop("sandbox_outcome", UNSET)
        sandbox_outcome: Union[Unset, CheckContentCredentialsJsonBodySandboxOutcome]
        if isinstance(_sandbox_outcome, Unset):
            sandbox_outcome = UNSET
        else:
            sandbox_outcome = CheckContentCredentialsJsonBodySandboxOutcome(
                _sandbox_outcome
            )

        check_content_credentials_json_body = cls(
            file=file,
            reference_id=reference_id,
            sandbox_outcome=sandbox_outcome,
        )

        check_content_credentials_json_body.additional_properties = d
        return check_content_credentials_json_body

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
