from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.workflow_catalog_currency import WorkflowCatalogCurrency
from ..models.workflow_catalog_environment import WorkflowCatalogEnvironment
from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
    from ..models.workflow_catalog_settings import WorkflowCatalogSettings
    from ..models.workflow_catalog_countries_type_0_item import (
        WorkflowCatalogCountriesType0Item,
    )
    from ..models.workflow_catalog_steps_item import WorkflowCatalogStepsItem


T = TypeVar("T", bound="WorkflowCatalog")


@_attrs_define
class WorkflowCatalog:
    """
    Attributes:
        environment (Union[Unset, WorkflowCatalogEnvironment]):
        currency (Union[Unset, WorkflowCatalogCurrency]):
        steps (Union[Unset, list['WorkflowCatalogStepsItem']]):
        settings (Union[Unset, WorkflowCatalogSettings]): minimum_age, ip_countries, location_countries, video_hours,
            four_eyes, outcome_overrides (reasons), score_thresholds (fields), status_rules (fields, ops, actions),
            document_rules.
        countries (Union[None, Unset, list['WorkflowCatalogCountriesType0Item']]):
        countries_error (Union[Unset, str]):
    """

    environment: Union[Unset, WorkflowCatalogEnvironment] = UNSET
    currency: Union[Unset, WorkflowCatalogCurrency] = UNSET
    steps: Union[Unset, list["WorkflowCatalogStepsItem"]] = UNSET
    settings: Union[Unset, "WorkflowCatalogSettings"] = UNSET
    countries: Union[None, Unset, list["WorkflowCatalogCountriesType0Item"]] = UNSET
    countries_error: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.workflow_catalog_settings import WorkflowCatalogSettings
        from ..models.workflow_catalog_countries_type_0_item import (
            WorkflowCatalogCountriesType0Item,
        )
        from ..models.workflow_catalog_steps_item import WorkflowCatalogStepsItem

        environment: Union[Unset, str] = UNSET
        if not isinstance(self.environment, Unset):
            environment = self.environment.value

        currency: Union[Unset, str] = UNSET
        if not isinstance(self.currency, Unset):
            currency = self.currency.value

        steps: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.steps, Unset):
            steps = []
            for steps_item_data in self.steps:
                steps_item = steps_item_data.to_dict()
                steps.append(steps_item)

        settings: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.settings, Unset):
            settings = self.settings.to_dict()

        countries: Union[None, Unset, list[dict[str, Any]]]
        if isinstance(self.countries, Unset):
            countries = UNSET
        elif isinstance(self.countries, list):
            countries = []
            for countries_type_0_item_data in self.countries:
                countries_type_0_item = countries_type_0_item_data.to_dict()
                countries.append(countries_type_0_item)

        else:
            countries = self.countries

        countries_error = self.countries_error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if environment is not UNSET:
            field_dict["environment"] = environment
        if currency is not UNSET:
            field_dict["currency"] = currency
        if steps is not UNSET:
            field_dict["steps"] = steps
        if settings is not UNSET:
            field_dict["settings"] = settings
        if countries is not UNSET:
            field_dict["countries"] = countries
        if countries_error is not UNSET:
            field_dict["countries_error"] = countries_error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workflow_catalog_settings import WorkflowCatalogSettings
        from ..models.workflow_catalog_countries_type_0_item import (
            WorkflowCatalogCountriesType0Item,
        )
        from ..models.workflow_catalog_steps_item import WorkflowCatalogStepsItem

        d = dict(src_dict)
        _environment = d.pop("environment", UNSET)
        environment: Union[Unset, WorkflowCatalogEnvironment]
        if isinstance(_environment, Unset):
            environment = UNSET
        else:
            environment = WorkflowCatalogEnvironment(_environment)

        _currency = d.pop("currency", UNSET)
        currency: Union[Unset, WorkflowCatalogCurrency]
        if isinstance(_currency, Unset):
            currency = UNSET
        else:
            currency = WorkflowCatalogCurrency(_currency)

        steps = []
        _steps = d.pop("steps", UNSET)
        for steps_item_data in _steps or []:
            steps_item = WorkflowCatalogStepsItem.from_dict(steps_item_data)

            steps.append(steps_item)

        _settings = d.pop("settings", UNSET)
        settings: Union[Unset, WorkflowCatalogSettings]
        if isinstance(_settings, Unset):
            settings = UNSET
        else:
            settings = WorkflowCatalogSettings.from_dict(_settings)

        def _parse_countries(
            data: object,
        ) -> Union[None, Unset, list["WorkflowCatalogCountriesType0Item"]]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                countries_type_0 = []
                _countries_type_0 = data
                for countries_type_0_item_data in _countries_type_0:
                    countries_type_0_item = WorkflowCatalogCountriesType0Item.from_dict(
                        countries_type_0_item_data
                    )

                    countries_type_0.append(countries_type_0_item)

                return countries_type_0
            except:  # noqa: E722
                pass
            return cast(
                Union[None, Unset, list["WorkflowCatalogCountriesType0Item"]], data
            )

        countries = _parse_countries(d.pop("countries", UNSET))

        countries_error = d.pop("countries_error", UNSET)

        workflow_catalog = cls(
            environment=environment,
            currency=currency,
            steps=steps,
            settings=settings,
            countries=countries,
            countries_error=countries_error,
        )

        workflow_catalog.additional_properties = d
        return workflow_catalog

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
