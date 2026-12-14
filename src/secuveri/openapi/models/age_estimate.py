from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.age_estimate_decision import AgeEstimateDecision
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import cast, Union
from typing import Union
from uuid import UUID
import datetime

if TYPE_CHECKING:
    from ..models.age_estimate_uncertainty import AgeEstimateUncertainty


T = TypeVar("T", bound="AgeEstimate")


@_attrs_define
class AgeEstimate:
    """
    Attributes:
        check_id (Union[Unset, UUID]):
        product (Union[Unset, str]):
        environment (Union[None, Unset, str]):
        sandbox (Union[Unset, bool]):
        checked_at (Union[Unset, datetime.datetime]):
        reference_id (Union[Unset, str]):
        signed_result (Union[Unset, str]): The same answer as an ES256 JWS, verifiable with /.well-known/jwks.json.
        decision (Union[Unset, AgeEstimateDecision]):
        over_threshold (Union[Unset, bool]):
        estimated_age (Union[None, Unset, float]):
        threshold (Union[Unset, int]):
        pass_age (Union[Unset, int]):
        uncertainty (Union[Unset, AgeEstimateUncertainty]):
    """

    check_id: Union[Unset, UUID] = UNSET
    product: Union[Unset, str] = UNSET
    environment: Union[None, Unset, str] = UNSET
    sandbox: Union[Unset, bool] = UNSET
    checked_at: Union[Unset, datetime.datetime] = UNSET
    reference_id: Union[Unset, str] = UNSET
    signed_result: Union[Unset, str] = UNSET
    decision: Union[Unset, AgeEstimateDecision] = UNSET
    over_threshold: Union[Unset, bool] = UNSET
    estimated_age: Union[None, Unset, float] = UNSET
    threshold: Union[Unset, int] = UNSET
    pass_age: Union[Unset, int] = UNSET
    uncertainty: Union[Unset, "AgeEstimateUncertainty"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.age_estimate_uncertainty import AgeEstimateUncertainty

        check_id: Union[Unset, str] = UNSET
        if not isinstance(self.check_id, Unset):
            check_id = str(self.check_id)

        product = self.product

        environment: Union[None, Unset, str]
        if isinstance(self.environment, Unset):
            environment = UNSET
        else:
            environment = self.environment

        sandbox = self.sandbox

        checked_at: Union[Unset, str] = UNSET
        if not isinstance(self.checked_at, Unset):
            checked_at = self.checked_at.isoformat()

        reference_id = self.reference_id

        signed_result = self.signed_result

        decision: Union[Unset, str] = UNSET
        if not isinstance(self.decision, Unset):
            decision = self.decision.value

        over_threshold = self.over_threshold

        estimated_age: Union[None, Unset, float]
        if isinstance(self.estimated_age, Unset):
            estimated_age = UNSET
        else:
            estimated_age = self.estimated_age

        threshold = self.threshold

        pass_age = self.pass_age

        uncertainty: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.uncertainty, Unset):
            uncertainty = self.uncertainty.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if check_id is not UNSET:
            field_dict["check_id"] = check_id
        if product is not UNSET:
            field_dict["product"] = product
        if environment is not UNSET:
            field_dict["environment"] = environment
        if sandbox is not UNSET:
            field_dict["sandbox"] = sandbox
        if checked_at is not UNSET:
            field_dict["checked_at"] = checked_at
        if reference_id is not UNSET:
            field_dict["reference_id"] = reference_id
        if signed_result is not UNSET:
            field_dict["signed_result"] = signed_result
        if decision is not UNSET:
            field_dict["decision"] = decision
        if over_threshold is not UNSET:
            field_dict["over_threshold"] = over_threshold
        if estimated_age is not UNSET:
            field_dict["estimated_age"] = estimated_age
        if threshold is not UNSET:
            field_dict["threshold"] = threshold
        if pass_age is not UNSET:
            field_dict["pass_age"] = pass_age
        if uncertainty is not UNSET:
            field_dict["uncertainty"] = uncertainty

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.age_estimate_uncertainty import AgeEstimateUncertainty

        d = dict(src_dict)
        _check_id = d.pop("check_id", UNSET)
        check_id: Union[Unset, UUID]
        if isinstance(_check_id, Unset):
            check_id = UNSET
        else:
            check_id = UUID(_check_id)

        product = d.pop("product", UNSET)

        def _parse_environment(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        environment = _parse_environment(d.pop("environment", UNSET))

        sandbox = d.pop("sandbox", UNSET)

        _checked_at = d.pop("checked_at", UNSET)
        checked_at: Union[Unset, datetime.datetime]
        if isinstance(_checked_at, Unset):
            checked_at = UNSET
        else:
            checked_at = isoparse(_checked_at)

        reference_id = d.pop("reference_id", UNSET)

        signed_result = d.pop("signed_result", UNSET)

        _decision = d.pop("decision", UNSET)
        decision: Union[Unset, AgeEstimateDecision]
        if isinstance(_decision, Unset):
            decision = UNSET
        else:
            decision = AgeEstimateDecision(_decision)

        over_threshold = d.pop("over_threshold", UNSET)

        def _parse_estimated_age(data: object) -> Union[None, Unset, float]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, float], data)

        estimated_age = _parse_estimated_age(d.pop("estimated_age", UNSET))

        threshold = d.pop("threshold", UNSET)

        pass_age = d.pop("pass_age", UNSET)

        _uncertainty = d.pop("uncertainty", UNSET)
        uncertainty: Union[Unset, AgeEstimateUncertainty]
        if isinstance(_uncertainty, Unset):
            uncertainty = UNSET
        else:
            uncertainty = AgeEstimateUncertainty.from_dict(_uncertainty)

        age_estimate = cls(
            check_id=check_id,
            product=product,
            environment=environment,
            sandbox=sandbox,
            checked_at=checked_at,
            reference_id=reference_id,
            signed_result=signed_result,
            decision=decision,
            over_threshold=over_threshold,
            estimated_age=estimated_age,
            threshold=threshold,
            pass_age=pass_age,
            uncertainty=uncertainty,
        )

        age_estimate.additional_properties = d
        return age_estimate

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
