from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.aml_screening_hits_item_list import AmlScreeningHitsItemList
from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
    from ..models.aml_screening_hits_item_pep_relation import (
        AmlScreeningHitsItemPepRelation,
    )
    from ..models.aml_screening_hits_item_breakdown import AmlScreeningHitsItemBreakdown


T = TypeVar("T", bound="AmlScreeningHitsItem")


@_attrs_define
class AmlScreeningHitsItem:
    """
    Attributes:
        list_ (Union[Unset, AmlScreeningHitsItemList]):
        entry_id (Union[Unset, str]):
        kind (Union[Unset, str]):
        matched_name (Union[Unset, str]):
        score (Union[Unset, float]):
        breakdown (Union[Unset, AmlScreeningHitsItemBreakdown]):
        programs (Union[Unset, list[str]]):
        listed_on (Union[None, Unset, str]):
        pep_relation (Union[Unset, AmlScreeningHitsItemPepRelation]): Only on PEP hits for a family member or close
            associate (not a PEP in their own right): the tie and the PEP's own entry.
    """

    list_: Union[Unset, AmlScreeningHitsItemList] = UNSET
    entry_id: Union[Unset, str] = UNSET
    kind: Union[Unset, str] = UNSET
    matched_name: Union[Unset, str] = UNSET
    score: Union[Unset, float] = UNSET
    breakdown: Union[Unset, "AmlScreeningHitsItemBreakdown"] = UNSET
    programs: Union[Unset, list[str]] = UNSET
    listed_on: Union[None, Unset, str] = UNSET
    pep_relation: Union[Unset, "AmlScreeningHitsItemPepRelation"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.aml_screening_hits_item_pep_relation import (
            AmlScreeningHitsItemPepRelation,
        )
        from ..models.aml_screening_hits_item_breakdown import (
            AmlScreeningHitsItemBreakdown,
        )

        list_: Union[Unset, str] = UNSET
        if not isinstance(self.list_, Unset):
            list_ = self.list_.value

        entry_id = self.entry_id

        kind = self.kind

        matched_name = self.matched_name

        score = self.score

        breakdown: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.breakdown, Unset):
            breakdown = self.breakdown.to_dict()

        programs: Union[Unset, list[str]] = UNSET
        if not isinstance(self.programs, Unset):
            programs = self.programs

        listed_on: Union[None, Unset, str]
        if isinstance(self.listed_on, Unset):
            listed_on = UNSET
        else:
            listed_on = self.listed_on

        pep_relation: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.pep_relation, Unset):
            pep_relation = self.pep_relation.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if list_ is not UNSET:
            field_dict["list"] = list_
        if entry_id is not UNSET:
            field_dict["entry_id"] = entry_id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if matched_name is not UNSET:
            field_dict["matched_name"] = matched_name
        if score is not UNSET:
            field_dict["score"] = score
        if breakdown is not UNSET:
            field_dict["breakdown"] = breakdown
        if programs is not UNSET:
            field_dict["programs"] = programs
        if listed_on is not UNSET:
            field_dict["listed_on"] = listed_on
        if pep_relation is not UNSET:
            field_dict["pep_relation"] = pep_relation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.aml_screening_hits_item_pep_relation import (
            AmlScreeningHitsItemPepRelation,
        )
        from ..models.aml_screening_hits_item_breakdown import (
            AmlScreeningHitsItemBreakdown,
        )

        d = dict(src_dict)
        _list_ = d.pop("list", UNSET)
        list_: Union[Unset, AmlScreeningHitsItemList]
        if isinstance(_list_, Unset):
            list_ = UNSET
        else:
            list_ = AmlScreeningHitsItemList(_list_)

        entry_id = d.pop("entry_id", UNSET)

        kind = d.pop("kind", UNSET)

        matched_name = d.pop("matched_name", UNSET)

        score = d.pop("score", UNSET)

        _breakdown = d.pop("breakdown", UNSET)
        breakdown: Union[Unset, AmlScreeningHitsItemBreakdown]
        if isinstance(_breakdown, Unset):
            breakdown = UNSET
        else:
            breakdown = AmlScreeningHitsItemBreakdown.from_dict(_breakdown)

        programs = cast(list[str], d.pop("programs", UNSET))

        def _parse_listed_on(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        listed_on = _parse_listed_on(d.pop("listed_on", UNSET))

        _pep_relation = d.pop("pep_relation", UNSET)
        pep_relation: Union[Unset, AmlScreeningHitsItemPepRelation]
        if isinstance(_pep_relation, Unset):
            pep_relation = UNSET
        else:
            pep_relation = AmlScreeningHitsItemPepRelation.from_dict(_pep_relation)

        aml_screening_hits_item = cls(
            list_=list_,
            entry_id=entry_id,
            kind=kind,
            matched_name=matched_name,
            score=score,
            breakdown=breakdown,
            programs=programs,
            listed_on=listed_on,
            pep_relation=pep_relation,
        )

        aml_screening_hits_item.additional_properties = d
        return aml_screening_hits_item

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
