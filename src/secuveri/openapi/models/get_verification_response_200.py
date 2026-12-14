from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
    from ..models.verification_summary import VerificationSummary


T = TypeVar("T", bound="GetVerificationResponse200")


@_attrs_define
class GetVerificationResponse200:
    """
    Attributes:
        verification (Union[Unset, VerificationSummary]):
    """

    verification: Union[Unset, "VerificationSummary"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.verification_summary import VerificationSummary

        verification: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.verification, Unset):
            verification = self.verification.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if verification is not UNSET:
            field_dict["verification"] = verification

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.verification_summary import VerificationSummary

        d = dict(src_dict)
        _verification = d.pop("verification", UNSET)
        verification: Union[Unset, VerificationSummary]
        if isinstance(_verification, Unset):
            verification = UNSET
        else:
            verification = VerificationSummary.from_dict(_verification)

        get_verification_response_200 = cls(
            verification=verification,
        )

        get_verification_response_200.additional_properties = d
        return get_verification_response_200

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
