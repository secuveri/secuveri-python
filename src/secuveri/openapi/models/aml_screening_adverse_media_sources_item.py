from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.aml_screening_adverse_media_sources_item_id import (
    AmlScreeningAdverseMediaSourcesItemId,
)
from ..models.aml_screening_adverse_media_sources_item_status import (
    AmlScreeningAdverseMediaSourcesItemStatus,
)
from ..types import UNSET, Unset
from typing import Union


T = TypeVar("T", bound="AmlScreeningAdverseMediaSourcesItem")


@_attrs_define
class AmlScreeningAdverseMediaSourcesItem:
    """
    Attributes:
        id (Union[Unset, AmlScreeningAdverseMediaSourcesItemId]):
        name (Union[Unset, str]):
        status (Union[Unset, AmlScreeningAdverseMediaSourcesItemStatus]):
        candidates (Union[Unset, int]):
        hits (Union[Unset, int]):
    """

    id: Union[Unset, AmlScreeningAdverseMediaSourcesItemId] = UNSET
    name: Union[Unset, str] = UNSET
    status: Union[Unset, AmlScreeningAdverseMediaSourcesItemStatus] = UNSET
    candidates: Union[Unset, int] = UNSET
    hits: Union[Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: Union[Unset, str] = UNSET
        if not isinstance(self.id, Unset):
            id = self.id.value

        name = self.name

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        candidates = self.candidates

        hits = self.hits

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if status is not UNSET:
            field_dict["status"] = status
        if candidates is not UNSET:
            field_dict["candidates"] = candidates
        if hits is not UNSET:
            field_dict["hits"] = hits

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: Union[Unset, AmlScreeningAdverseMediaSourcesItemId]
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = AmlScreeningAdverseMediaSourcesItemId(_id)

        name = d.pop("name", UNSET)

        _status = d.pop("status", UNSET)
        status: Union[Unset, AmlScreeningAdverseMediaSourcesItemStatus]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = AmlScreeningAdverseMediaSourcesItemStatus(_status)

        candidates = d.pop("candidates", UNSET)

        hits = d.pop("hits", UNSET)

        aml_screening_adverse_media_sources_item = cls(
            id=id,
            name=name,
            status=status,
            candidates=candidates,
            hits=hits,
        )

        aml_screening_adverse_media_sources_item.additional_properties = d
        return aml_screening_adverse_media_sources_item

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
