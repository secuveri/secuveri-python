from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.aml_screening_adverse_media_hits_item_severity import (
    AmlScreeningAdverseMediaHitsItemSeverity,
)
from ..models.aml_screening_adverse_media_hits_item_source_type import (
    AmlScreeningAdverseMediaHitsItemSourceType,
)
from ..models.aml_screening_adverse_media_hits_item_stage_type_1 import (
    AmlScreeningAdverseMediaHitsItemStageType1,
)
from ..models.aml_screening_adverse_media_hits_item_stage_type_2_type_1 import (
    AmlScreeningAdverseMediaHitsItemStageType2Type1,
)
from ..models.aml_screening_adverse_media_hits_item_stage_type_3_type_1 import (
    AmlScreeningAdverseMediaHitsItemStageType3Type1,
)
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import cast, Union
from typing import Union
import datetime

if TYPE_CHECKING:
    from ..models.aml_screening_adverse_media_hits_item_other_sources_item import (
        AmlScreeningAdverseMediaHitsItemOtherSourcesItem,
    )
    from ..models.aml_screening_adverse_media_hits_item_evidence import (
        AmlScreeningAdverseMediaHitsItemEvidence,
    )


T = TypeVar("T", bound="AmlScreeningAdverseMediaHitsItem")


@_attrs_define
class AmlScreeningAdverseMediaHitsItem:
    """
    Attributes:
        id (Union[Unset, str]):
        origin (Union[Unset, str]):
        source_type (Union[Unset, AmlScreeningAdverseMediaHitsItemSourceType]):
        headline (Union[Unset, str]):
        url (Union[Unset, str]):
        source (Union[Unset, str]): Publisher host, or the regulator (FINMA, SEC, BaFin, ESMA).
        publisher_country (Union[None, Unset, str]): ISO alpha-3.
        language (Union[None, Unset, str]): ISO 639-1.
        published_at (Union[None, Unset, datetime.datetime]):
        categories (Union[Unset, list[str]]):
        stage (Union[AmlScreeningAdverseMediaHitsItemStageType1, AmlScreeningAdverseMediaHitsItemStageType2Type1,
            AmlScreeningAdverseMediaHitsItemStageType3Type1, None, Unset]):
        severity (Union[Unset, AmlScreeningAdverseMediaHitsItemSeverity]):
        relevance (Union[Unset, int]):
        risk_score (Union[Unset, int]):
        snippet (Union[None, Unset, str]):
        summary (Union[Unset, str]):
        keywords (Union[Unset, list[str]]):
        evidence (Union[Unset, AmlScreeningAdverseMediaHitsItemEvidence]):
        other_sources (Union[Unset, list['AmlScreeningAdverseMediaHitsItemOtherSourcesItem']]):
    """

    id: Union[Unset, str] = UNSET
    origin: Union[Unset, str] = UNSET
    source_type: Union[Unset, AmlScreeningAdverseMediaHitsItemSourceType] = UNSET
    headline: Union[Unset, str] = UNSET
    url: Union[Unset, str] = UNSET
    source: Union[Unset, str] = UNSET
    publisher_country: Union[None, Unset, str] = UNSET
    language: Union[None, Unset, str] = UNSET
    published_at: Union[None, Unset, datetime.datetime] = UNSET
    categories: Union[Unset, list[str]] = UNSET
    stage: Union[
        AmlScreeningAdverseMediaHitsItemStageType1,
        AmlScreeningAdverseMediaHitsItemStageType2Type1,
        AmlScreeningAdverseMediaHitsItemStageType3Type1,
        None,
        Unset,
    ] = UNSET
    severity: Union[Unset, AmlScreeningAdverseMediaHitsItemSeverity] = UNSET
    relevance: Union[Unset, int] = UNSET
    risk_score: Union[Unset, int] = UNSET
    snippet: Union[None, Unset, str] = UNSET
    summary: Union[Unset, str] = UNSET
    keywords: Union[Unset, list[str]] = UNSET
    evidence: Union[Unset, "AmlScreeningAdverseMediaHitsItemEvidence"] = UNSET
    other_sources: Union[
        Unset, list["AmlScreeningAdverseMediaHitsItemOtherSourcesItem"]
    ] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.aml_screening_adverse_media_hits_item_other_sources_item import (
            AmlScreeningAdverseMediaHitsItemOtherSourcesItem,
        )
        from ..models.aml_screening_adverse_media_hits_item_evidence import (
            AmlScreeningAdverseMediaHitsItemEvidence,
        )

        id = self.id

        origin = self.origin

        source_type: Union[Unset, str] = UNSET
        if not isinstance(self.source_type, Unset):
            source_type = self.source_type.value

        headline = self.headline

        url = self.url

        source = self.source

        publisher_country: Union[None, Unset, str]
        if isinstance(self.publisher_country, Unset):
            publisher_country = UNSET
        else:
            publisher_country = self.publisher_country

        language: Union[None, Unset, str]
        if isinstance(self.language, Unset):
            language = UNSET
        else:
            language = self.language

        published_at: Union[None, Unset, str]
        if isinstance(self.published_at, Unset):
            published_at = UNSET
        elif isinstance(self.published_at, datetime.datetime):
            published_at = self.published_at.isoformat()
        else:
            published_at = self.published_at

        categories: Union[Unset, list[str]] = UNSET
        if not isinstance(self.categories, Unset):
            categories = self.categories

        stage: Union[None, Unset, str]
        if isinstance(self.stage, Unset):
            stage = UNSET
        elif isinstance(self.stage, AmlScreeningAdverseMediaHitsItemStageType1):
            stage = self.stage.value
        elif isinstance(self.stage, AmlScreeningAdverseMediaHitsItemStageType2Type1):
            stage = self.stage.value
        elif isinstance(self.stage, AmlScreeningAdverseMediaHitsItemStageType3Type1):
            stage = self.stage.value
        else:
            stage = self.stage

        severity: Union[Unset, str] = UNSET
        if not isinstance(self.severity, Unset):
            severity = self.severity.value

        relevance = self.relevance

        risk_score = self.risk_score

        snippet: Union[None, Unset, str]
        if isinstance(self.snippet, Unset):
            snippet = UNSET
        else:
            snippet = self.snippet

        summary = self.summary

        keywords: Union[Unset, list[str]] = UNSET
        if not isinstance(self.keywords, Unset):
            keywords = self.keywords

        evidence: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.evidence, Unset):
            evidence = self.evidence.to_dict()

        other_sources: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.other_sources, Unset):
            other_sources = []
            for other_sources_item_data in self.other_sources:
                other_sources_item = other_sources_item_data.to_dict()
                other_sources.append(other_sources_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if origin is not UNSET:
            field_dict["origin"] = origin
        if source_type is not UNSET:
            field_dict["source_type"] = source_type
        if headline is not UNSET:
            field_dict["headline"] = headline
        if url is not UNSET:
            field_dict["url"] = url
        if source is not UNSET:
            field_dict["source"] = source
        if publisher_country is not UNSET:
            field_dict["publisher_country"] = publisher_country
        if language is not UNSET:
            field_dict["language"] = language
        if published_at is not UNSET:
            field_dict["published_at"] = published_at
        if categories is not UNSET:
            field_dict["categories"] = categories
        if stage is not UNSET:
            field_dict["stage"] = stage
        if severity is not UNSET:
            field_dict["severity"] = severity
        if relevance is not UNSET:
            field_dict["relevance"] = relevance
        if risk_score is not UNSET:
            field_dict["risk_score"] = risk_score
        if snippet is not UNSET:
            field_dict["snippet"] = snippet
        if summary is not UNSET:
            field_dict["summary"] = summary
        if keywords is not UNSET:
            field_dict["keywords"] = keywords
        if evidence is not UNSET:
            field_dict["evidence"] = evidence
        if other_sources is not UNSET:
            field_dict["other_sources"] = other_sources

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.aml_screening_adverse_media_hits_item_other_sources_item import (
            AmlScreeningAdverseMediaHitsItemOtherSourcesItem,
        )
        from ..models.aml_screening_adverse_media_hits_item_evidence import (
            AmlScreeningAdverseMediaHitsItemEvidence,
        )

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        origin = d.pop("origin", UNSET)

        _source_type = d.pop("source_type", UNSET)
        source_type: Union[Unset, AmlScreeningAdverseMediaHitsItemSourceType]
        if isinstance(_source_type, Unset):
            source_type = UNSET
        else:
            source_type = AmlScreeningAdverseMediaHitsItemSourceType(_source_type)

        headline = d.pop("headline", UNSET)

        url = d.pop("url", UNSET)

        source = d.pop("source", UNSET)

        def _parse_publisher_country(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        publisher_country = _parse_publisher_country(d.pop("publisher_country", UNSET))

        def _parse_language(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        language = _parse_language(d.pop("language", UNSET))

        def _parse_published_at(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                published_at_type_0 = isoparse(data)

                return published_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        published_at = _parse_published_at(d.pop("published_at", UNSET))

        categories = cast(list[str], d.pop("categories", UNSET))

        def _parse_stage(
            data: object,
        ) -> Union[
            AmlScreeningAdverseMediaHitsItemStageType1,
            AmlScreeningAdverseMediaHitsItemStageType2Type1,
            AmlScreeningAdverseMediaHitsItemStageType3Type1,
            None,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                stage_type_1 = AmlScreeningAdverseMediaHitsItemStageType1(data)

                return stage_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                stage_type_2_type_1 = AmlScreeningAdverseMediaHitsItemStageType2Type1(
                    data
                )

                return stage_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                stage_type_3_type_1 = AmlScreeningAdverseMediaHitsItemStageType3Type1(
                    data
                )

                return stage_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    AmlScreeningAdverseMediaHitsItemStageType1,
                    AmlScreeningAdverseMediaHitsItemStageType2Type1,
                    AmlScreeningAdverseMediaHitsItemStageType3Type1,
                    None,
                    Unset,
                ],
                data,
            )

        stage = _parse_stage(d.pop("stage", UNSET))

        _severity = d.pop("severity", UNSET)
        severity: Union[Unset, AmlScreeningAdverseMediaHitsItemSeverity]
        if isinstance(_severity, Unset):
            severity = UNSET
        else:
            severity = AmlScreeningAdverseMediaHitsItemSeverity(_severity)

        relevance = d.pop("relevance", UNSET)

        risk_score = d.pop("risk_score", UNSET)

        def _parse_snippet(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        snippet = _parse_snippet(d.pop("snippet", UNSET))

        summary = d.pop("summary", UNSET)

        keywords = cast(list[str], d.pop("keywords", UNSET))

        _evidence = d.pop("evidence", UNSET)
        evidence: Union[Unset, AmlScreeningAdverseMediaHitsItemEvidence]
        if isinstance(_evidence, Unset):
            evidence = UNSET
        else:
            evidence = AmlScreeningAdverseMediaHitsItemEvidence.from_dict(_evidence)

        other_sources = []
        _other_sources = d.pop("other_sources", UNSET)
        for other_sources_item_data in _other_sources or []:
            other_sources_item = (
                AmlScreeningAdverseMediaHitsItemOtherSourcesItem.from_dict(
                    other_sources_item_data
                )
            )

            other_sources.append(other_sources_item)

        aml_screening_adverse_media_hits_item = cls(
            id=id,
            origin=origin,
            source_type=source_type,
            headline=headline,
            url=url,
            source=source,
            publisher_country=publisher_country,
            language=language,
            published_at=published_at,
            categories=categories,
            stage=stage,
            severity=severity,
            relevance=relevance,
            risk_score=risk_score,
            snippet=snippet,
            summary=summary,
            keywords=keywords,
            evidence=evidence,
            other_sources=other_sources,
        )

        aml_screening_adverse_media_hits_item.additional_properties = d
        return aml_screening_adverse_media_hits_item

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
