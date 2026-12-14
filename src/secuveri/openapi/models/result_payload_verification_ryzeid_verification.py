from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.result_payload_verification_ryzeid_verification_pad import (
    ResultPayloadVerificationRyzeidVerificationPad,
)
from ..models.result_payload_verification_ryzeid_verification_state import (
    ResultPayloadVerificationRyzeidVerificationState,
)
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import Union
import datetime


T = TypeVar("T", bound="ResultPayloadVerificationRyzeidVerification")


@_attrs_define
class ResultPayloadVerificationRyzeidVerification:
    """Result of the workflow's RyzeID account-control check, when settled. PAD is advisory and preserves its measured or
    unavailable state.

        Attributes:
            state (ResultPayloadVerificationRyzeidVerificationState):
            verified_at (Union[Unset, datetime.datetime]):
            pad (Union[Unset, ResultPayloadVerificationRyzeidVerificationPad]):
    """

    state: ResultPayloadVerificationRyzeidVerificationState
    verified_at: Union[Unset, datetime.datetime] = UNSET
    pad: Union[Unset, ResultPayloadVerificationRyzeidVerificationPad] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        state = self.state.value

        verified_at: Union[Unset, str] = UNSET
        if not isinstance(self.verified_at, Unset):
            verified_at = self.verified_at.isoformat()

        pad: Union[Unset, str] = UNSET
        if not isinstance(self.pad, Unset):
            pad = self.pad.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "state": state,
            }
        )
        if verified_at is not UNSET:
            field_dict["verified_at"] = verified_at
        if pad is not UNSET:
            field_dict["pad"] = pad

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        state = ResultPayloadVerificationRyzeidVerificationState(d.pop("state"))

        _verified_at = d.pop("verified_at", UNSET)
        verified_at: Union[Unset, datetime.datetime]
        if isinstance(_verified_at, Unset):
            verified_at = UNSET
        else:
            verified_at = isoparse(_verified_at)

        _pad = d.pop("pad", UNSET)
        pad: Union[Unset, ResultPayloadVerificationRyzeidVerificationPad]
        if isinstance(_pad, Unset):
            pad = UNSET
        else:
            pad = ResultPayloadVerificationRyzeidVerificationPad(_pad)

        result_payload_verification_ryzeid_verification = cls(
            state=state,
            verified_at=verified_at,
            pad=pad,
        )

        result_payload_verification_ryzeid_verification.additional_properties = d
        return result_payload_verification_ryzeid_verification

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
