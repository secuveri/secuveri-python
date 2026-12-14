from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import Literal, Union, cast


T = TypeVar("T", bound="GetFaceCheckAttestationResponse409")


@_attrs_define
class GetFaceCheckAttestationResponse409:
    """
    Attributes:
        status (Union[Literal['NOT_APPROVED'], Unset]):
    """

    status: Union[Literal["NOT_APPROVED"], Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = cast(Union[Literal["NOT_APPROVED"], Unset], d.pop("status", UNSET))
        if status != "NOT_APPROVED" and not isinstance(status, Unset):
            raise ValueError(f"status must match const 'NOT_APPROVED', got '{status}'")

        get_face_check_attestation_response_409 = cls(
            status=status,
        )

        get_face_check_attestation_response_409.additional_properties = d
        return get_face_check_attestation_response_409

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
