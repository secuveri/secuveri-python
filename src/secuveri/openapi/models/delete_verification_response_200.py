from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import Literal, Union, cast
from typing import Union


T = TypeVar("T", bound="DeleteVerificationResponse200")


@_attrs_define
class DeleteVerificationResponse200:
    """
    Attributes:
        deleted (Union[Literal[True], Unset]):
        verification_id (Union[Unset, str]):
    """

    deleted: Union[Literal[True], Unset] = UNSET
    verification_id: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deleted = self.deleted

        verification_id = self.verification_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if deleted is not UNSET:
            field_dict["deleted"] = deleted
        if verification_id is not UNSET:
            field_dict["verification_id"] = verification_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        deleted = cast(Union[Literal[True], Unset], d.pop("deleted", UNSET))
        if deleted != True and not isinstance(deleted, Unset):
            raise ValueError(f"deleted must match const True, got '{deleted}'")

        verification_id = d.pop("verification_id", UNSET)

        delete_verification_response_200 = cls(
            deleted=deleted,
            verification_id=verification_id,
        )

        delete_verification_response_200.additional_properties = d
        return delete_verification_response_200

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
