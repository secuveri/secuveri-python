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


T = TypeVar("T", bound="ListVerificationsResponse200")


@_attrs_define
class ListVerificationsResponse200:
    """
    Attributes:
        verifications (Union[Unset, list['VerificationSummary']]):
        has_more (Union[Unset, bool]):
    """

    verifications: Union[Unset, list["VerificationSummary"]] = UNSET
    has_more: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.verification_summary import VerificationSummary

        verifications: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.verifications, Unset):
            verifications = []
            for verifications_item_data in self.verifications:
                verifications_item = verifications_item_data.to_dict()
                verifications.append(verifications_item)

        has_more = self.has_more

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if verifications is not UNSET:
            field_dict["verifications"] = verifications
        if has_more is not UNSET:
            field_dict["has_more"] = has_more

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.verification_summary import VerificationSummary

        d = dict(src_dict)
        verifications = []
        _verifications = d.pop("verifications", UNSET)
        for verifications_item_data in _verifications or []:
            verifications_item = VerificationSummary.from_dict(verifications_item_data)

            verifications.append(verifications_item)

        has_more = d.pop("has_more", UNSET)

        list_verifications_response_200 = cls(
            verifications=verifications,
            has_more=has_more,
        )

        list_verifications_response_200.additional_properties = d
        return list_verifications_response_200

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
