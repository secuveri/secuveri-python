from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.face_match_decision import FaceMatchDecision
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import cast, Union
from typing import Union
from uuid import UUID
import datetime


T = TypeVar("T", bound="FaceMatch")


@_attrs_define
class FaceMatch:
    """
    Attributes:
        check_id (Union[Unset, UUID]):
        product (Union[Unset, str]):
        environment (Union[None, Unset, str]):
        sandbox (Union[Unset, bool]):
        checked_at (Union[Unset, datetime.datetime]):
        reference_id (Union[Unset, str]):
        signed_result (Union[Unset, str]): The same answer as an ES256 JWS, verifiable with /.well-known/jwks.json.
        decision (Union[Unset, FaceMatchDecision]):
        match (Union[Unset, bool]):
        score (Union[None, Unset, float]): Similarity score, about 0 for different people.
        threshold (Union[Unset, float]):
    """

    check_id: Union[Unset, UUID] = UNSET
    product: Union[Unset, str] = UNSET
    environment: Union[None, Unset, str] = UNSET
    sandbox: Union[Unset, bool] = UNSET
    checked_at: Union[Unset, datetime.datetime] = UNSET
    reference_id: Union[Unset, str] = UNSET
    signed_result: Union[Unset, str] = UNSET
    decision: Union[Unset, FaceMatchDecision] = UNSET
    match: Union[Unset, bool] = UNSET
    score: Union[None, Unset, float] = UNSET
    threshold: Union[Unset, float] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        match = self.match

        score: Union[None, Unset, float]
        if isinstance(self.score, Unset):
            score = UNSET
        else:
            score = self.score

        threshold = self.threshold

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
        if match is not UNSET:
            field_dict["match"] = match
        if score is not UNSET:
            field_dict["score"] = score
        if threshold is not UNSET:
            field_dict["threshold"] = threshold

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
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
        decision: Union[Unset, FaceMatchDecision]
        if isinstance(_decision, Unset):
            decision = UNSET
        else:
            decision = FaceMatchDecision(_decision)

        match = d.pop("match", UNSET)

        def _parse_score(data: object) -> Union[None, Unset, float]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, float], data)

        score = _parse_score(d.pop("score", UNSET))

        threshold = d.pop("threshold", UNSET)

        face_match = cls(
            check_id=check_id,
            product=product,
            environment=environment,
            sandbox=sandbox,
            checked_at=checked_at,
            reference_id=reference_id,
            signed_result=signed_result,
            decision=decision,
            match=match,
            score=score,
            threshold=threshold,
        )

        face_match.additional_properties = d
        return face_match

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
