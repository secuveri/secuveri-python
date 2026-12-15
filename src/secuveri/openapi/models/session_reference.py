from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.session_reference_source import SessionReferenceSource
from ..types import UNSET, Unset
from typing import Union


T = TypeVar("T", bound="SessionReference")


@_attrs_define
class SessionReference:
    """type reauth: whose stored face is the reference.

    Attributes:
        verification_id (Union[Unset, str]):
        source (Union[Unset, SessionReferenceSource]):
    """

    verification_id: Union[Unset, str] = UNSET
    source: Union[Unset, SessionReferenceSource] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        verification_id = self.verification_id

        source: Union[Unset, str] = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if verification_id is not UNSET:
            field_dict["verification_id"] = verification_id
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        verification_id = d.pop("verification_id", UNSET)

        _source = d.pop("source", UNSET)
        source: Union[Unset, SessionReferenceSource]
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = SessionReferenceSource(_source)

        session_reference = cls(
            verification_id=verification_id,
            source=source,
        )

        session_reference.additional_properties = d
        return session_reference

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
