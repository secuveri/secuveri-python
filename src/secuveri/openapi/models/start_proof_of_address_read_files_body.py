from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.start_proof_of_address_read_files_body_max_age_days import (
    StartProofOfAddressReadFilesBodyMaxAgeDays,
)
from ..models.start_proof_of_address_read_files_body_sandbox_outcome import (
    StartProofOfAddressReadFilesBodySandboxOutcome,
)
from ..types import File, FileTypes
from ..types import UNSET, Unset
from io import BytesIO
from typing import Union


T = TypeVar("T", bound="StartProofOfAddressReadFilesBody")


@_attrs_define
class StartProofOfAddressReadFilesBody:
    """
    Attributes:
        given_names (str):
        surname (str):
        file (File): PDF, JPEG, PNG, WebP, HEIC or AVIF, at most 10 MB.
        country (Union[Unset, str]): Expected country of the address, ISO 3166-1.
        postcode (Union[Unset, str]): Expected postcode; answered as postcode_match.
        max_age_days (Union[Unset, StartProofOfAddressReadFilesBodyMaxAgeDays]):  Default:
            StartProofOfAddressReadFilesBodyMaxAgeDays.VALUE_90.
        reference_id (Union[Unset, str]): Your own id, echoed in the answer.
        sandbox_outcome (Union[Unset, StartProofOfAddressReadFilesBodySandboxOutcome]): Sandbox keys only: which test
            answer to return. No model runs and nothing is charged.
    """

    given_names: str
    surname: str
    file: File
    country: Union[Unset, str] = UNSET
    postcode: Union[Unset, str] = UNSET
    max_age_days: Union[Unset, StartProofOfAddressReadFilesBodyMaxAgeDays] = (
        StartProofOfAddressReadFilesBodyMaxAgeDays.VALUE_90
    )
    reference_id: Union[Unset, str] = UNSET
    sandbox_outcome: Union[Unset, StartProofOfAddressReadFilesBodySandboxOutcome] = (
        UNSET
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        given_names = self.given_names

        surname = self.surname

        file = self.file.to_tuple()

        country = self.country

        postcode = self.postcode

        max_age_days: Union[Unset, int] = UNSET
        if not isinstance(self.max_age_days, Unset):
            max_age_days = self.max_age_days.value

        reference_id = self.reference_id

        sandbox_outcome: Union[Unset, str] = UNSET
        if not isinstance(self.sandbox_outcome, Unset):
            sandbox_outcome = self.sandbox_outcome.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "given_names": given_names,
                "surname": surname,
                "file": file,
            }
        )
        if country is not UNSET:
            field_dict["country"] = country
        if postcode is not UNSET:
            field_dict["postcode"] = postcode
        if max_age_days is not UNSET:
            field_dict["max_age_days"] = max_age_days
        if reference_id is not UNSET:
            field_dict["reference_id"] = reference_id
        if sandbox_outcome is not UNSET:
            field_dict["sandbox_outcome"] = sandbox_outcome

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(
            ("given_names", (None, str(self.given_names).encode(), "text/plain"))
        )

        files.append(("surname", (None, str(self.surname).encode(), "text/plain")))

        files.append(("file", self.file.to_tuple()))

        if not isinstance(self.country, Unset):
            files.append(("country", (None, str(self.country).encode(), "text/plain")))

        if not isinstance(self.postcode, Unset):
            files.append(
                ("postcode", (None, str(self.postcode).encode(), "text/plain"))
            )

        if not isinstance(self.max_age_days, Unset):
            files.append(
                (
                    "max_age_days",
                    (None, str(self.max_age_days.value).encode(), "text/plain"),
                )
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
        given_names = d.pop("given_names")

        surname = d.pop("surname")

        file = File(payload=BytesIO(d.pop("file")))

        country = d.pop("country", UNSET)

        postcode = d.pop("postcode", UNSET)

        _max_age_days = d.pop("max_age_days", UNSET)
        max_age_days: Union[Unset, StartProofOfAddressReadFilesBodyMaxAgeDays]
        if isinstance(_max_age_days, Unset):
            max_age_days = UNSET
        else:
            max_age_days = StartProofOfAddressReadFilesBodyMaxAgeDays(_max_age_days)

        reference_id = d.pop("reference_id", UNSET)

        _sandbox_outcome = d.pop("sandbox_outcome", UNSET)
        sandbox_outcome: Union[Unset, StartProofOfAddressReadFilesBodySandboxOutcome]
        if isinstance(_sandbox_outcome, Unset):
            sandbox_outcome = UNSET
        else:
            sandbox_outcome = StartProofOfAddressReadFilesBodySandboxOutcome(
                _sandbox_outcome
            )

        start_proof_of_address_read_files_body = cls(
            given_names=given_names,
            surname=surname,
            file=file,
            country=country,
            postcode=postcode,
            max_age_days=max_age_days,
            reference_id=reference_id,
            sandbox_outcome=sandbox_outcome,
        )

        start_proof_of_address_read_files_body.additional_properties = d
        return start_proof_of_address_read_files_body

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
