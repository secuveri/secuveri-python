from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.aml_screening_adverse_media_state import AmlScreeningAdverseMediaState
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import Union
import datetime

if TYPE_CHECKING:
    from ..models.aml_screening_adverse_media_hits_item import (
        AmlScreeningAdverseMediaHitsItem,
    )
    from ..models.aml_screening_adverse_media_sources_item import (
        AmlScreeningAdverseMediaSourcesItem,
    )


T = TypeVar("T", bound="AmlScreeningAdverseMedia")


@_attrs_define
class AmlScreeningAdverseMedia:
    """Only with include_adverse_media.

    Attributes:
        state (Union[Unset, AmlScreeningAdverseMediaState]):
        risk_score (Union[Unset, int]):
        screened_at (Union[Unset, datetime.datetime]):
        warnings (Union[Unset, list[str]]):
        sources (Union[Unset, list['AmlScreeningAdverseMediaSourcesItem']]):
        hits (Union[Unset, list['AmlScreeningAdverseMediaHitsItem']]):
    """

    state: Union[Unset, AmlScreeningAdverseMediaState] = UNSET
    risk_score: Union[Unset, int] = UNSET
    screened_at: Union[Unset, datetime.datetime] = UNSET
    warnings: Union[Unset, list[str]] = UNSET
    sources: Union[Unset, list["AmlScreeningAdverseMediaSourcesItem"]] = UNSET
    hits: Union[Unset, list["AmlScreeningAdverseMediaHitsItem"]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.aml_screening_adverse_media_hits_item import (
            AmlScreeningAdverseMediaHitsItem,
        )
        from ..models.aml_screening_adverse_media_sources_item import (
            AmlScreeningAdverseMediaSourcesItem,
        )

        state: Union[Unset, str] = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        risk_score = self.risk_score

        screened_at: Union[Unset, str] = UNSET
        if not isinstance(self.screened_at, Unset):
            screened_at = self.screened_at.isoformat()

        warnings: Union[Unset, list[str]] = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = self.warnings

        sources: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.sources, Unset):
            sources = []
            for sources_item_data in self.sources:
                sources_item = sources_item_data.to_dict()
                sources.append(sources_item)

        hits: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.hits, Unset):
            hits = []
            for hits_item_data in self.hits:
                hits_item = hits_item_data.to_dict()
                hits.append(hits_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if state is not UNSET:
            field_dict["state"] = state
        if risk_score is not UNSET:
            field_dict["risk_score"] = risk_score
        if screened_at is not UNSET:
            field_dict["screened_at"] = screened_at
        if warnings is not UNSET:
            field_dict["warnings"] = warnings
        if sources is not UNSET:
            field_dict["sources"] = sources
        if hits is not UNSET:
            field_dict["hits"] = hits

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.aml_screening_adverse_media_hits_item import (
            AmlScreeningAdverseMediaHitsItem,
        )
        from ..models.aml_screening_adverse_media_sources_item import (
            AmlScreeningAdverseMediaSourcesItem,
        )

        d = dict(src_dict)
        _state = d.pop("state", UNSET)
        state: Union[Unset, AmlScreeningAdverseMediaState]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = AmlScreeningAdverseMediaState(_state)

        risk_score = d.pop("risk_score", UNSET)

        _screened_at = d.pop("screened_at", UNSET)
        screened_at: Union[Unset, datetime.datetime]
        if isinstance(_screened_at, Unset):
            screened_at = UNSET
        else:
            screened_at = isoparse(_screened_at)

        warnings = cast(list[str], d.pop("warnings", UNSET))

        sources = []
        _sources = d.pop("sources", UNSET)
        for sources_item_data in _sources or []:
            sources_item = AmlScreeningAdverseMediaSourcesItem.from_dict(
                sources_item_data
            )

            sources.append(sources_item)

        hits = []
        _hits = d.pop("hits", UNSET)
        for hits_item_data in _hits or []:
            hits_item = AmlScreeningAdverseMediaHitsItem.from_dict(hits_item_data)

            hits.append(hits_item)

        aml_screening_adverse_media = cls(
            state=state,
            risk_score=risk_score,
            screened_at=screened_at,
            warnings=warnings,
            sources=sources,
            hits=hits,
        )

        aml_screening_adverse_media.additional_properties = d
        return aml_screening_adverse_media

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
