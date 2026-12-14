from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.aml_screening_hits_item_pep_relation_relation import (
    AmlScreeningHitsItemPepRelationRelation,
)
from ..types import UNSET, Unset
from typing import Union


T = TypeVar("T", bound="AmlScreeningHitsItemPepRelation")


@_attrs_define
class AmlScreeningHitsItemPepRelation:
    """Only on PEP hits for a family member or close associate (not a PEP in their own right): the tie and the PEP's own
    entry.

        Attributes:
            relation (Union[Unset, AmlScreeningHitsItemPepRelationRelation]):
            of_entry_id (Union[Unset, str]):
            of_name (Union[Unset, str]):
    """

    relation: Union[Unset, AmlScreeningHitsItemPepRelationRelation] = UNSET
    of_entry_id: Union[Unset, str] = UNSET
    of_name: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        relation: Union[Unset, str] = UNSET
        if not isinstance(self.relation, Unset):
            relation = self.relation.value

        of_entry_id = self.of_entry_id

        of_name = self.of_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if relation is not UNSET:
            field_dict["relation"] = relation
        if of_entry_id is not UNSET:
            field_dict["of_entry_id"] = of_entry_id
        if of_name is not UNSET:
            field_dict["of_name"] = of_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _relation = d.pop("relation", UNSET)
        relation: Union[Unset, AmlScreeningHitsItemPepRelationRelation]
        if isinstance(_relation, Unset):
            relation = UNSET
        else:
            relation = AmlScreeningHitsItemPepRelationRelation(_relation)

        of_entry_id = d.pop("of_entry_id", UNSET)

        of_name = d.pop("of_name", UNSET)

        aml_screening_hits_item_pep_relation = cls(
            relation=relation,
            of_entry_id=of_entry_id,
            of_name=of_name,
        )

        aml_screening_hits_item_pep_relation.additional_properties = d
        return aml_screening_hits_item_pep_relation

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
