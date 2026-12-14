from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.aml_screening_state import AmlScreeningState
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import Union
import datetime

if TYPE_CHECKING:
    from ..models.aml_screening_adverse_media import AmlScreeningAdverseMedia
    from ..models.aml_screening_hits_item import AmlScreeningHitsItem
    from ..models.aml_screening_lists_item import AmlScreeningListsItem


T = TypeVar("T", bound="AmlScreening")


@_attrs_define
class AmlScreening:
    """
    Attributes:
        screening_id (Union[Unset, str]):
        state (Union[Unset, AmlScreeningState]):
        hits (Union[Unset, list['AmlScreeningHitsItem']]):
        lists (Union[Unset, list['AmlScreeningListsItem']]): The list versions used.
        include_peps (Union[Unset, bool]):
        adverse_media (Union[Unset, AmlScreeningAdverseMedia]): Only with include_adverse_media.
        screened_at (Union[Unset, datetime.datetime]):
        reference (Union[Unset, str]):
        signed_result (Union[Unset, str]): The same answer as an ES256 JWS (typ aml_screening).
    """

    screening_id: Union[Unset, str] = UNSET
    state: Union[Unset, AmlScreeningState] = UNSET
    hits: Union[Unset, list["AmlScreeningHitsItem"]] = UNSET
    lists: Union[Unset, list["AmlScreeningListsItem"]] = UNSET
    include_peps: Union[Unset, bool] = UNSET
    adverse_media: Union[Unset, "AmlScreeningAdverseMedia"] = UNSET
    screened_at: Union[Unset, datetime.datetime] = UNSET
    reference: Union[Unset, str] = UNSET
    signed_result: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.aml_screening_adverse_media import AmlScreeningAdverseMedia
        from ..models.aml_screening_hits_item import AmlScreeningHitsItem
        from ..models.aml_screening_lists_item import AmlScreeningListsItem

        screening_id = self.screening_id

        state: Union[Unset, str] = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        hits: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.hits, Unset):
            hits = []
            for hits_item_data in self.hits:
                hits_item = hits_item_data.to_dict()
                hits.append(hits_item)

        lists: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.lists, Unset):
            lists = []
            for lists_item_data in self.lists:
                lists_item = lists_item_data.to_dict()
                lists.append(lists_item)

        include_peps = self.include_peps

        adverse_media: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.adverse_media, Unset):
            adverse_media = self.adverse_media.to_dict()

        screened_at: Union[Unset, str] = UNSET
        if not isinstance(self.screened_at, Unset):
            screened_at = self.screened_at.isoformat()

        reference = self.reference

        signed_result = self.signed_result

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if screening_id is not UNSET:
            field_dict["screening_id"] = screening_id
        if state is not UNSET:
            field_dict["state"] = state
        if hits is not UNSET:
            field_dict["hits"] = hits
        if lists is not UNSET:
            field_dict["lists"] = lists
        if include_peps is not UNSET:
            field_dict["include_peps"] = include_peps
        if adverse_media is not UNSET:
            field_dict["adverse_media"] = adverse_media
        if screened_at is not UNSET:
            field_dict["screened_at"] = screened_at
        if reference is not UNSET:
            field_dict["reference"] = reference
        if signed_result is not UNSET:
            field_dict["signed_result"] = signed_result

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.aml_screening_adverse_media import AmlScreeningAdverseMedia
        from ..models.aml_screening_hits_item import AmlScreeningHitsItem
        from ..models.aml_screening_lists_item import AmlScreeningListsItem

        d = dict(src_dict)
        screening_id = d.pop("screening_id", UNSET)

        _state = d.pop("state", UNSET)
        state: Union[Unset, AmlScreeningState]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = AmlScreeningState(_state)

        hits = []
        _hits = d.pop("hits", UNSET)
        for hits_item_data in _hits or []:
            hits_item = AmlScreeningHitsItem.from_dict(hits_item_data)

            hits.append(hits_item)

        lists = []
        _lists = d.pop("lists", UNSET)
        for lists_item_data in _lists or []:
            lists_item = AmlScreeningListsItem.from_dict(lists_item_data)

            lists.append(lists_item)

        include_peps = d.pop("include_peps", UNSET)

        _adverse_media = d.pop("adverse_media", UNSET)
        adverse_media: Union[Unset, AmlScreeningAdverseMedia]
        if isinstance(_adverse_media, Unset):
            adverse_media = UNSET
        else:
            adverse_media = AmlScreeningAdverseMedia.from_dict(_adverse_media)

        _screened_at = d.pop("screened_at", UNSET)
        screened_at: Union[Unset, datetime.datetime]
        if isinstance(_screened_at, Unset):
            screened_at = UNSET
        else:
            screened_at = isoparse(_screened_at)

        reference = d.pop("reference", UNSET)

        signed_result = d.pop("signed_result", UNSET)

        aml_screening = cls(
            screening_id=screening_id,
            state=state,
            hits=hits,
            lists=lists,
            include_peps=include_peps,
            adverse_media=adverse_media,
            screened_at=screened_at,
            reference=reference,
            signed_result=signed_result,
        )

        aml_screening.additional_properties = d
        return aml_screening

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
