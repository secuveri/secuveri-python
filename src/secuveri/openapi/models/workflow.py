from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.workflow_environment import WorkflowEnvironment
from ..models.workflow_status import WorkflowStatus
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import cast, Union
from typing import Union
from uuid import UUID
import datetime

if TYPE_CHECKING:
    from ..models.workflow_status_rules_item import WorkflowStatusRulesItem
    from ..models.workflow_step_configs import WorkflowStepConfigs
    from ..models.workflow_score_thresholds import WorkflowScoreThresholds
    from ..models.workflow_location_countries_type_0 import (
        WorkflowLocationCountriesType0,
    )
    from ..models.workflow_outcome_overrides import WorkflowOutcomeOverrides
    from ..models.workflow_document_rules_item import WorkflowDocumentRulesItem
    from ..models.workflow_ip_countries_type_0 import WorkflowIpCountriesType0
    from ..models.workflow_video_hours_type_0 import WorkflowVideoHoursType0


T = TypeVar("T", bound="Workflow")


@_attrs_define
class Workflow:
    """
    Attributes:
        id (Union[Unset, UUID]):
        name (Union[Unset, str]):
        description (Union[Unset, str]):
        environment (Union[Unset, WorkflowEnvironment]):
        status (Union[Unset, WorkflowStatus]):
        active (Union[Unset, bool]):
        minimum_age (Union[None, Unset, int]):
        ip_countries (Union['WorkflowIpCountriesType0', None, Unset]):
        location_countries (Union['WorkflowLocationCountriesType0', None, Unset]):
        video_hours (Union['WorkflowVideoHoursType0', None, Unset]):
        four_eyes (Union[Unset, bool]):
        outcome_overrides (Union[Unset, WorkflowOutcomeOverrides]):
        score_thresholds (Union[Unset, WorkflowScoreThresholds]):
        status_rules (Union[Unset, list['WorkflowStatusRulesItem']]):
        steps (Union[Unset, list[str]]):
        step_configs (Union[Unset, WorkflowStepConfigs]): Every option of the workflow's steps, defaults filled in.
        document_rules (Union[Unset, list['WorkflowDocumentRulesItem']]):
        created_at (Union[Unset, datetime.datetime]):
        updated_at (Union[Unset, datetime.datetime]):
        published_at (Union[None, Unset, datetime.datetime]):
        price_per_verification_chf (Union[Unset, float]): What one verification of this workflow costs; business
            verification is charged per company on top.
    """

    id: Union[Unset, UUID] = UNSET
    name: Union[Unset, str] = UNSET
    description: Union[Unset, str] = UNSET
    environment: Union[Unset, WorkflowEnvironment] = UNSET
    status: Union[Unset, WorkflowStatus] = UNSET
    active: Union[Unset, bool] = UNSET
    minimum_age: Union[None, Unset, int] = UNSET
    ip_countries: Union["WorkflowIpCountriesType0", None, Unset] = UNSET
    location_countries: Union["WorkflowLocationCountriesType0", None, Unset] = UNSET
    video_hours: Union["WorkflowVideoHoursType0", None, Unset] = UNSET
    four_eyes: Union[Unset, bool] = UNSET
    outcome_overrides: Union[Unset, "WorkflowOutcomeOverrides"] = UNSET
    score_thresholds: Union[Unset, "WorkflowScoreThresholds"] = UNSET
    status_rules: Union[Unset, list["WorkflowStatusRulesItem"]] = UNSET
    steps: Union[Unset, list[str]] = UNSET
    step_configs: Union[Unset, "WorkflowStepConfigs"] = UNSET
    document_rules: Union[Unset, list["WorkflowDocumentRulesItem"]] = UNSET
    created_at: Union[Unset, datetime.datetime] = UNSET
    updated_at: Union[Unset, datetime.datetime] = UNSET
    published_at: Union[None, Unset, datetime.datetime] = UNSET
    price_per_verification_chf: Union[Unset, float] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.workflow_status_rules_item import WorkflowStatusRulesItem
        from ..models.workflow_step_configs import WorkflowStepConfigs
        from ..models.workflow_score_thresholds import WorkflowScoreThresholds
        from ..models.workflow_location_countries_type_0 import (
            WorkflowLocationCountriesType0,
        )
        from ..models.workflow_outcome_overrides import WorkflowOutcomeOverrides
        from ..models.workflow_document_rules_item import WorkflowDocumentRulesItem
        from ..models.workflow_ip_countries_type_0 import WorkflowIpCountriesType0
        from ..models.workflow_video_hours_type_0 import WorkflowVideoHoursType0

        id: Union[Unset, str] = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name = self.name

        description = self.description

        environment: Union[Unset, str] = UNSET
        if not isinstance(self.environment, Unset):
            environment = self.environment.value

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        active = self.active

        minimum_age: Union[None, Unset, int]
        if isinstance(self.minimum_age, Unset):
            minimum_age = UNSET
        else:
            minimum_age = self.minimum_age

        ip_countries: Union[None, Unset, dict[str, Any]]
        if isinstance(self.ip_countries, Unset):
            ip_countries = UNSET
        elif isinstance(self.ip_countries, WorkflowIpCountriesType0):
            ip_countries = self.ip_countries.to_dict()
        else:
            ip_countries = self.ip_countries

        location_countries: Union[None, Unset, dict[str, Any]]
        if isinstance(self.location_countries, Unset):
            location_countries = UNSET
        elif isinstance(self.location_countries, WorkflowLocationCountriesType0):
            location_countries = self.location_countries.to_dict()
        else:
            location_countries = self.location_countries

        video_hours: Union[None, Unset, dict[str, Any]]
        if isinstance(self.video_hours, Unset):
            video_hours = UNSET
        elif isinstance(self.video_hours, WorkflowVideoHoursType0):
            video_hours = self.video_hours.to_dict()
        else:
            video_hours = self.video_hours

        four_eyes = self.four_eyes

        outcome_overrides: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.outcome_overrides, Unset):
            outcome_overrides = self.outcome_overrides.to_dict()

        score_thresholds: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.score_thresholds, Unset):
            score_thresholds = self.score_thresholds.to_dict()

        status_rules: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.status_rules, Unset):
            status_rules = []
            for status_rules_item_data in self.status_rules:
                status_rules_item = status_rules_item_data.to_dict()
                status_rules.append(status_rules_item)

        steps: Union[Unset, list[str]] = UNSET
        if not isinstance(self.steps, Unset):
            steps = self.steps

        step_configs: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.step_configs, Unset):
            step_configs = self.step_configs.to_dict()

        document_rules: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.document_rules, Unset):
            document_rules = []
            for document_rules_item_data in self.document_rules:
                document_rules_item = document_rules_item_data.to_dict()
                document_rules.append(document_rules_item)

        created_at: Union[Unset, str] = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: Union[Unset, str] = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        published_at: Union[None, Unset, str]
        if isinstance(self.published_at, Unset):
            published_at = UNSET
        elif isinstance(self.published_at, datetime.datetime):
            published_at = self.published_at.isoformat()
        else:
            published_at = self.published_at

        price_per_verification_chf = self.price_per_verification_chf

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if environment is not UNSET:
            field_dict["environment"] = environment
        if status is not UNSET:
            field_dict["status"] = status
        if active is not UNSET:
            field_dict["active"] = active
        if minimum_age is not UNSET:
            field_dict["minimum_age"] = minimum_age
        if ip_countries is not UNSET:
            field_dict["ip_countries"] = ip_countries
        if location_countries is not UNSET:
            field_dict["location_countries"] = location_countries
        if video_hours is not UNSET:
            field_dict["video_hours"] = video_hours
        if four_eyes is not UNSET:
            field_dict["four_eyes"] = four_eyes
        if outcome_overrides is not UNSET:
            field_dict["outcome_overrides"] = outcome_overrides
        if score_thresholds is not UNSET:
            field_dict["score_thresholds"] = score_thresholds
        if status_rules is not UNSET:
            field_dict["status_rules"] = status_rules
        if steps is not UNSET:
            field_dict["steps"] = steps
        if step_configs is not UNSET:
            field_dict["step_configs"] = step_configs
        if document_rules is not UNSET:
            field_dict["document_rules"] = document_rules
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if published_at is not UNSET:
            field_dict["published_at"] = published_at
        if price_per_verification_chf is not UNSET:
            field_dict["price_per_verification_chf"] = price_per_verification_chf

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workflow_status_rules_item import WorkflowStatusRulesItem
        from ..models.workflow_step_configs import WorkflowStepConfigs
        from ..models.workflow_score_thresholds import WorkflowScoreThresholds
        from ..models.workflow_location_countries_type_0 import (
            WorkflowLocationCountriesType0,
        )
        from ..models.workflow_outcome_overrides import WorkflowOutcomeOverrides
        from ..models.workflow_document_rules_item import WorkflowDocumentRulesItem
        from ..models.workflow_ip_countries_type_0 import WorkflowIpCountriesType0
        from ..models.workflow_video_hours_type_0 import WorkflowVideoHoursType0

        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: Union[Unset, UUID]
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        _environment = d.pop("environment", UNSET)
        environment: Union[Unset, WorkflowEnvironment]
        if isinstance(_environment, Unset):
            environment = UNSET
        else:
            environment = WorkflowEnvironment(_environment)

        _status = d.pop("status", UNSET)
        status: Union[Unset, WorkflowStatus]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = WorkflowStatus(_status)

        active = d.pop("active", UNSET)

        def _parse_minimum_age(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        minimum_age = _parse_minimum_age(d.pop("minimum_age", UNSET))

        def _parse_ip_countries(
            data: object,
        ) -> Union["WorkflowIpCountriesType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ip_countries_type_0 = WorkflowIpCountriesType0.from_dict(data)

                return ip_countries_type_0
            except:  # noqa: E722
                pass
            return cast(Union["WorkflowIpCountriesType0", None, Unset], data)

        ip_countries = _parse_ip_countries(d.pop("ip_countries", UNSET))

        def _parse_location_countries(
            data: object,
        ) -> Union["WorkflowLocationCountriesType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                location_countries_type_0 = WorkflowLocationCountriesType0.from_dict(
                    data
                )

                return location_countries_type_0
            except:  # noqa: E722
                pass
            return cast(Union["WorkflowLocationCountriesType0", None, Unset], data)

        location_countries = _parse_location_countries(
            d.pop("location_countries", UNSET)
        )

        def _parse_video_hours(
            data: object,
        ) -> Union["WorkflowVideoHoursType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                video_hours_type_0 = WorkflowVideoHoursType0.from_dict(data)

                return video_hours_type_0
            except:  # noqa: E722
                pass
            return cast(Union["WorkflowVideoHoursType0", None, Unset], data)

        video_hours = _parse_video_hours(d.pop("video_hours", UNSET))

        four_eyes = d.pop("four_eyes", UNSET)

        _outcome_overrides = d.pop("outcome_overrides", UNSET)
        outcome_overrides: Union[Unset, WorkflowOutcomeOverrides]
        if isinstance(_outcome_overrides, Unset):
            outcome_overrides = UNSET
        else:
            outcome_overrides = WorkflowOutcomeOverrides.from_dict(_outcome_overrides)

        _score_thresholds = d.pop("score_thresholds", UNSET)
        score_thresholds: Union[Unset, WorkflowScoreThresholds]
        if isinstance(_score_thresholds, Unset):
            score_thresholds = UNSET
        else:
            score_thresholds = WorkflowScoreThresholds.from_dict(_score_thresholds)

        status_rules = []
        _status_rules = d.pop("status_rules", UNSET)
        for status_rules_item_data in _status_rules or []:
            status_rules_item = WorkflowStatusRulesItem.from_dict(
                status_rules_item_data
            )

            status_rules.append(status_rules_item)

        steps = cast(list[str], d.pop("steps", UNSET))

        _step_configs = d.pop("step_configs", UNSET)
        step_configs: Union[Unset, WorkflowStepConfigs]
        if isinstance(_step_configs, Unset):
            step_configs = UNSET
        else:
            step_configs = WorkflowStepConfigs.from_dict(_step_configs)

        document_rules = []
        _document_rules = d.pop("document_rules", UNSET)
        for document_rules_item_data in _document_rules or []:
            document_rules_item = WorkflowDocumentRulesItem.from_dict(
                document_rules_item_data
            )

            document_rules.append(document_rules_item)

        _created_at = d.pop("created_at", UNSET)
        created_at: Union[Unset, datetime.datetime]
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: Union[Unset, datetime.datetime]
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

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

        price_per_verification_chf = d.pop("price_per_verification_chf", UNSET)

        workflow = cls(
            id=id,
            name=name,
            description=description,
            environment=environment,
            status=status,
            active=active,
            minimum_age=minimum_age,
            ip_countries=ip_countries,
            location_countries=location_countries,
            video_hours=video_hours,
            four_eyes=four_eyes,
            outcome_overrides=outcome_overrides,
            score_thresholds=score_thresholds,
            status_rules=status_rules,
            steps=steps,
            step_configs=step_configs,
            document_rules=document_rules,
            created_at=created_at,
            updated_at=updated_at,
            published_at=published_at,
            price_per_verification_chf=price_per_verification_chf,
        )

        workflow.additional_properties = d
        return workflow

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
