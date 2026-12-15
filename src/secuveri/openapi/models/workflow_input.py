from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.workflow_input_environment import WorkflowInputEnvironment
from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
    from ..models.workflow_input_outcome_overrides import WorkflowInputOutcomeOverrides
    from ..models.workflow_input_step_configs import WorkflowInputStepConfigs
    from ..models.workflow_input_score_thresholds import WorkflowInputScoreThresholds
    from ..models.workflow_input_location_countries_type_0 import (
        WorkflowInputLocationCountriesType0,
    )
    from ..models.workflow_input_ip_countries_type_0 import (
        WorkflowInputIpCountriesType0,
    )
    from ..models.workflow_input_video_hours_type_0 import WorkflowInputVideoHoursType0
    from ..models.workflow_input_document_rules_item import (
        WorkflowInputDocumentRulesItem,
    )
    from ..models.workflow_input_status_rules_item import WorkflowInputStatusRulesItem


T = TypeVar("T", bound="WorkflowInput")


@_attrs_define
class WorkflowInput:
    """
    Attributes:
        name (str):
        steps (list[str]): Step ids from the catalog, in the order the person sees them.
        description (Union[Unset, str]):
        environment (Union[Unset, WorkflowInputEnvironment]): Optional; must be the key's environment.
        minimum_age (Union[None, Unset, int]): Needs identity-document.
        ip_countries (Union['WorkflowInputIpCountriesType0', None, Unset]):
        location_countries (Union['WorkflowInputLocationCountriesType0', None, Unset]): Location check: the countries
            the device's location must (allow) or must not (block) be in. Needs location-check.
        video_hours (Union['WorkflowInputVideoHoursType0', None, Unset]): Video identification office hours; null: calls
            at any time. Needs video-identification.
        four_eyes (Union[Unset, bool]):
        outcome_overrides (Union[Unset, WorkflowInputOutcomeOverrides]):
        score_thresholds (Union[Unset, WorkflowInputScoreThresholds]):
        status_rules (Union[Unset, list['WorkflowInputStatusRulesItem']]):
        step_configs (Union[Unset, WorkflowInputStepConfigs]): Step id to {option id: boolean}, only for options that
            differ from their default.
        document_rules (Union[Unset, list['WorkflowInputDocumentRulesItem']]):
    """

    name: str
    steps: list[str]
    description: Union[Unset, str] = UNSET
    environment: Union[Unset, WorkflowInputEnvironment] = UNSET
    minimum_age: Union[None, Unset, int] = UNSET
    ip_countries: Union["WorkflowInputIpCountriesType0", None, Unset] = UNSET
    location_countries: Union["WorkflowInputLocationCountriesType0", None, Unset] = (
        UNSET
    )
    video_hours: Union["WorkflowInputVideoHoursType0", None, Unset] = UNSET
    four_eyes: Union[Unset, bool] = UNSET
    outcome_overrides: Union[Unset, "WorkflowInputOutcomeOverrides"] = UNSET
    score_thresholds: Union[Unset, "WorkflowInputScoreThresholds"] = UNSET
    status_rules: Union[Unset, list["WorkflowInputStatusRulesItem"]] = UNSET
    step_configs: Union[Unset, "WorkflowInputStepConfigs"] = UNSET
    document_rules: Union[Unset, list["WorkflowInputDocumentRulesItem"]] = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.workflow_input_outcome_overrides import (
            WorkflowInputOutcomeOverrides,
        )
        from ..models.workflow_input_step_configs import WorkflowInputStepConfigs
        from ..models.workflow_input_score_thresholds import (
            WorkflowInputScoreThresholds,
        )
        from ..models.workflow_input_location_countries_type_0 import (
            WorkflowInputLocationCountriesType0,
        )
        from ..models.workflow_input_ip_countries_type_0 import (
            WorkflowInputIpCountriesType0,
        )
        from ..models.workflow_input_video_hours_type_0 import (
            WorkflowInputVideoHoursType0,
        )
        from ..models.workflow_input_document_rules_item import (
            WorkflowInputDocumentRulesItem,
        )
        from ..models.workflow_input_status_rules_item import (
            WorkflowInputStatusRulesItem,
        )

        name = self.name

        steps = self.steps

        description = self.description

        environment: Union[Unset, str] = UNSET
        if not isinstance(self.environment, Unset):
            environment = self.environment.value

        minimum_age: Union[None, Unset, int]
        if isinstance(self.minimum_age, Unset):
            minimum_age = UNSET
        else:
            minimum_age = self.minimum_age

        ip_countries: Union[None, Unset, dict[str, Any]]
        if isinstance(self.ip_countries, Unset):
            ip_countries = UNSET
        elif isinstance(self.ip_countries, WorkflowInputIpCountriesType0):
            ip_countries = self.ip_countries.to_dict()
        else:
            ip_countries = self.ip_countries

        location_countries: Union[None, Unset, dict[str, Any]]
        if isinstance(self.location_countries, Unset):
            location_countries = UNSET
        elif isinstance(self.location_countries, WorkflowInputLocationCountriesType0):
            location_countries = self.location_countries.to_dict()
        else:
            location_countries = self.location_countries

        video_hours: Union[None, Unset, dict[str, Any]]
        if isinstance(self.video_hours, Unset):
            video_hours = UNSET
        elif isinstance(self.video_hours, WorkflowInputVideoHoursType0):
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

        step_configs: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.step_configs, Unset):
            step_configs = self.step_configs.to_dict()

        document_rules: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.document_rules, Unset):
            document_rules = []
            for document_rules_item_data in self.document_rules:
                document_rules_item = document_rules_item_data.to_dict()
                document_rules.append(document_rules_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "steps": steps,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if environment is not UNSET:
            field_dict["environment"] = environment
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
        if step_configs is not UNSET:
            field_dict["step_configs"] = step_configs
        if document_rules is not UNSET:
            field_dict["document_rules"] = document_rules

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workflow_input_outcome_overrides import (
            WorkflowInputOutcomeOverrides,
        )
        from ..models.workflow_input_step_configs import WorkflowInputStepConfigs
        from ..models.workflow_input_score_thresholds import (
            WorkflowInputScoreThresholds,
        )
        from ..models.workflow_input_location_countries_type_0 import (
            WorkflowInputLocationCountriesType0,
        )
        from ..models.workflow_input_ip_countries_type_0 import (
            WorkflowInputIpCountriesType0,
        )
        from ..models.workflow_input_video_hours_type_0 import (
            WorkflowInputVideoHoursType0,
        )
        from ..models.workflow_input_document_rules_item import (
            WorkflowInputDocumentRulesItem,
        )
        from ..models.workflow_input_status_rules_item import (
            WorkflowInputStatusRulesItem,
        )

        d = dict(src_dict)
        name = d.pop("name")

        steps = cast(list[str], d.pop("steps"))

        description = d.pop("description", UNSET)

        _environment = d.pop("environment", UNSET)
        environment: Union[Unset, WorkflowInputEnvironment]
        if isinstance(_environment, Unset):
            environment = UNSET
        else:
            environment = WorkflowInputEnvironment(_environment)

        def _parse_minimum_age(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        minimum_age = _parse_minimum_age(d.pop("minimum_age", UNSET))

        def _parse_ip_countries(
            data: object,
        ) -> Union["WorkflowInputIpCountriesType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ip_countries_type_0 = WorkflowInputIpCountriesType0.from_dict(data)

                return ip_countries_type_0
            except:  # noqa: E722
                pass
            return cast(Union["WorkflowInputIpCountriesType0", None, Unset], data)

        ip_countries = _parse_ip_countries(d.pop("ip_countries", UNSET))

        def _parse_location_countries(
            data: object,
        ) -> Union["WorkflowInputLocationCountriesType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                location_countries_type_0 = (
                    WorkflowInputLocationCountriesType0.from_dict(data)
                )

                return location_countries_type_0
            except:  # noqa: E722
                pass
            return cast(Union["WorkflowInputLocationCountriesType0", None, Unset], data)

        location_countries = _parse_location_countries(
            d.pop("location_countries", UNSET)
        )

        def _parse_video_hours(
            data: object,
        ) -> Union["WorkflowInputVideoHoursType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                video_hours_type_0 = WorkflowInputVideoHoursType0.from_dict(data)

                return video_hours_type_0
            except:  # noqa: E722
                pass
            return cast(Union["WorkflowInputVideoHoursType0", None, Unset], data)

        video_hours = _parse_video_hours(d.pop("video_hours", UNSET))

        four_eyes = d.pop("four_eyes", UNSET)

        _outcome_overrides = d.pop("outcome_overrides", UNSET)
        outcome_overrides: Union[Unset, WorkflowInputOutcomeOverrides]
        if isinstance(_outcome_overrides, Unset):
            outcome_overrides = UNSET
        else:
            outcome_overrides = WorkflowInputOutcomeOverrides.from_dict(
                _outcome_overrides
            )

        _score_thresholds = d.pop("score_thresholds", UNSET)
        score_thresholds: Union[Unset, WorkflowInputScoreThresholds]
        if isinstance(_score_thresholds, Unset):
            score_thresholds = UNSET
        else:
            score_thresholds = WorkflowInputScoreThresholds.from_dict(_score_thresholds)

        status_rules = []
        _status_rules = d.pop("status_rules", UNSET)
        for status_rules_item_data in _status_rules or []:
            status_rules_item = WorkflowInputStatusRulesItem.from_dict(
                status_rules_item_data
            )

            status_rules.append(status_rules_item)

        _step_configs = d.pop("step_configs", UNSET)
        step_configs: Union[Unset, WorkflowInputStepConfigs]
        if isinstance(_step_configs, Unset):
            step_configs = UNSET
        else:
            step_configs = WorkflowInputStepConfigs.from_dict(_step_configs)

        document_rules = []
        _document_rules = d.pop("document_rules", UNSET)
        for document_rules_item_data in _document_rules or []:
            document_rules_item = WorkflowInputDocumentRulesItem.from_dict(
                document_rules_item_data
            )

            document_rules.append(document_rules_item)

        workflow_input = cls(
            name=name,
            steps=steps,
            description=description,
            environment=environment,
            minimum_age=minimum_age,
            ip_countries=ip_countries,
            location_countries=location_countries,
            video_hours=video_hours,
            four_eyes=four_eyes,
            outcome_overrides=outcome_overrides,
            score_thresholds=score_thresholds,
            status_rules=status_rules,
            step_configs=step_configs,
            document_rules=document_rules,
        )

        return workflow_input
