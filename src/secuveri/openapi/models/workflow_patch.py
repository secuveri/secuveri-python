from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
    from ..models.workflow_patch_location_countries_type_0 import (
        WorkflowPatchLocationCountriesType0,
    )
    from ..models.workflow_patch_ip_countries_type_0 import (
        WorkflowPatchIpCountriesType0,
    )
    from ..models.workflow_patch_document_rules_item import (
        WorkflowPatchDocumentRulesItem,
    )
    from ..models.workflow_patch_video_hours_type_0 import WorkflowPatchVideoHoursType0
    from ..models.workflow_patch_step_configs import WorkflowPatchStepConfigs
    from ..models.workflow_patch_status_rules_item import WorkflowPatchStatusRulesItem
    from ..models.workflow_patch_score_thresholds import WorkflowPatchScoreThresholds
    from ..models.workflow_patch_outcome_overrides import WorkflowPatchOutcomeOverrides


T = TypeVar("T", bound="WorkflowPatch")


@_attrs_define
class WorkflowPatch:
    """Any field of WorkflowInput, plus active.

    Attributes:
        name (Union[Unset, str]):
        description (Union[Unset, str]):
        minimum_age (Union[None, Unset, int]):
        ip_countries (Union['WorkflowPatchIpCountriesType0', None, Unset]):
        location_countries (Union['WorkflowPatchLocationCountriesType0', None, Unset]):
        video_hours (Union['WorkflowPatchVideoHoursType0', None, Unset]):
        four_eyes (Union[Unset, bool]):
        outcome_overrides (Union[Unset, WorkflowPatchOutcomeOverrides]):
        score_thresholds (Union[Unset, WorkflowPatchScoreThresholds]):
        status_rules (Union[Unset, list['WorkflowPatchStatusRulesItem']]):
        steps (Union[Unset, list[str]]):
        step_configs (Union[Unset, WorkflowPatchStepConfigs]):
        document_rules (Union[Unset, list['WorkflowPatchDocumentRulesItem']]):
        active (Union[Unset, bool]): false takes the workflow out of use; it can be turned on again.
    """

    name: Union[Unset, str] = UNSET
    description: Union[Unset, str] = UNSET
    minimum_age: Union[None, Unset, int] = UNSET
    ip_countries: Union["WorkflowPatchIpCountriesType0", None, Unset] = UNSET
    location_countries: Union["WorkflowPatchLocationCountriesType0", None, Unset] = (
        UNSET
    )
    video_hours: Union["WorkflowPatchVideoHoursType0", None, Unset] = UNSET
    four_eyes: Union[Unset, bool] = UNSET
    outcome_overrides: Union[Unset, "WorkflowPatchOutcomeOverrides"] = UNSET
    score_thresholds: Union[Unset, "WorkflowPatchScoreThresholds"] = UNSET
    status_rules: Union[Unset, list["WorkflowPatchStatusRulesItem"]] = UNSET
    steps: Union[Unset, list[str]] = UNSET
    step_configs: Union[Unset, "WorkflowPatchStepConfigs"] = UNSET
    document_rules: Union[Unset, list["WorkflowPatchDocumentRulesItem"]] = UNSET
    active: Union[Unset, bool] = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.workflow_patch_location_countries_type_0 import (
            WorkflowPatchLocationCountriesType0,
        )
        from ..models.workflow_patch_ip_countries_type_0 import (
            WorkflowPatchIpCountriesType0,
        )
        from ..models.workflow_patch_document_rules_item import (
            WorkflowPatchDocumentRulesItem,
        )
        from ..models.workflow_patch_video_hours_type_0 import (
            WorkflowPatchVideoHoursType0,
        )
        from ..models.workflow_patch_step_configs import WorkflowPatchStepConfigs
        from ..models.workflow_patch_status_rules_item import (
            WorkflowPatchStatusRulesItem,
        )
        from ..models.workflow_patch_score_thresholds import (
            WorkflowPatchScoreThresholds,
        )
        from ..models.workflow_patch_outcome_overrides import (
            WorkflowPatchOutcomeOverrides,
        )

        name = self.name

        description = self.description

        minimum_age: Union[None, Unset, int]
        if isinstance(self.minimum_age, Unset):
            minimum_age = UNSET
        else:
            minimum_age = self.minimum_age

        ip_countries: Union[None, Unset, dict[str, Any]]
        if isinstance(self.ip_countries, Unset):
            ip_countries = UNSET
        elif isinstance(self.ip_countries, WorkflowPatchIpCountriesType0):
            ip_countries = self.ip_countries.to_dict()
        else:
            ip_countries = self.ip_countries

        location_countries: Union[None, Unset, dict[str, Any]]
        if isinstance(self.location_countries, Unset):
            location_countries = UNSET
        elif isinstance(self.location_countries, WorkflowPatchLocationCountriesType0):
            location_countries = self.location_countries.to_dict()
        else:
            location_countries = self.location_countries

        video_hours: Union[None, Unset, dict[str, Any]]
        if isinstance(self.video_hours, Unset):
            video_hours = UNSET
        elif isinstance(self.video_hours, WorkflowPatchVideoHoursType0):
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

        active = self.active

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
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
        if active is not UNSET:
            field_dict["active"] = active

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workflow_patch_location_countries_type_0 import (
            WorkflowPatchLocationCountriesType0,
        )
        from ..models.workflow_patch_ip_countries_type_0 import (
            WorkflowPatchIpCountriesType0,
        )
        from ..models.workflow_patch_document_rules_item import (
            WorkflowPatchDocumentRulesItem,
        )
        from ..models.workflow_patch_video_hours_type_0 import (
            WorkflowPatchVideoHoursType0,
        )
        from ..models.workflow_patch_step_configs import WorkflowPatchStepConfigs
        from ..models.workflow_patch_status_rules_item import (
            WorkflowPatchStatusRulesItem,
        )
        from ..models.workflow_patch_score_thresholds import (
            WorkflowPatchScoreThresholds,
        )
        from ..models.workflow_patch_outcome_overrides import (
            WorkflowPatchOutcomeOverrides,
        )

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        def _parse_minimum_age(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        minimum_age = _parse_minimum_age(d.pop("minimum_age", UNSET))

        def _parse_ip_countries(
            data: object,
        ) -> Union["WorkflowPatchIpCountriesType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ip_countries_type_0 = WorkflowPatchIpCountriesType0.from_dict(data)

                return ip_countries_type_0
            except:  # noqa: E722
                pass
            return cast(Union["WorkflowPatchIpCountriesType0", None, Unset], data)

        ip_countries = _parse_ip_countries(d.pop("ip_countries", UNSET))

        def _parse_location_countries(
            data: object,
        ) -> Union["WorkflowPatchLocationCountriesType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                location_countries_type_0 = (
                    WorkflowPatchLocationCountriesType0.from_dict(data)
                )

                return location_countries_type_0
            except:  # noqa: E722
                pass
            return cast(Union["WorkflowPatchLocationCountriesType0", None, Unset], data)

        location_countries = _parse_location_countries(
            d.pop("location_countries", UNSET)
        )

        def _parse_video_hours(
            data: object,
        ) -> Union["WorkflowPatchVideoHoursType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                video_hours_type_0 = WorkflowPatchVideoHoursType0.from_dict(data)

                return video_hours_type_0
            except:  # noqa: E722
                pass
            return cast(Union["WorkflowPatchVideoHoursType0", None, Unset], data)

        video_hours = _parse_video_hours(d.pop("video_hours", UNSET))

        four_eyes = d.pop("four_eyes", UNSET)

        _outcome_overrides = d.pop("outcome_overrides", UNSET)
        outcome_overrides: Union[Unset, WorkflowPatchOutcomeOverrides]
        if isinstance(_outcome_overrides, Unset):
            outcome_overrides = UNSET
        else:
            outcome_overrides = WorkflowPatchOutcomeOverrides.from_dict(
                _outcome_overrides
            )

        _score_thresholds = d.pop("score_thresholds", UNSET)
        score_thresholds: Union[Unset, WorkflowPatchScoreThresholds]
        if isinstance(_score_thresholds, Unset):
            score_thresholds = UNSET
        else:
            score_thresholds = WorkflowPatchScoreThresholds.from_dict(_score_thresholds)

        status_rules = []
        _status_rules = d.pop("status_rules", UNSET)
        for status_rules_item_data in _status_rules or []:
            status_rules_item = WorkflowPatchStatusRulesItem.from_dict(
                status_rules_item_data
            )

            status_rules.append(status_rules_item)

        steps = cast(list[str], d.pop("steps", UNSET))

        _step_configs = d.pop("step_configs", UNSET)
        step_configs: Union[Unset, WorkflowPatchStepConfigs]
        if isinstance(_step_configs, Unset):
            step_configs = UNSET
        else:
            step_configs = WorkflowPatchStepConfigs.from_dict(_step_configs)

        document_rules = []
        _document_rules = d.pop("document_rules", UNSET)
        for document_rules_item_data in _document_rules or []:
            document_rules_item = WorkflowPatchDocumentRulesItem.from_dict(
                document_rules_item_data
            )

            document_rules.append(document_rules_item)

        active = d.pop("active", UNSET)

        workflow_patch = cls(
            name=name,
            description=description,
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
            active=active,
        )

        return workflow_patch
