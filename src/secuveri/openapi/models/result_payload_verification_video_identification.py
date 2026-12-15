from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.result_payload_verification_video_identification_decision_type_1 import (
    ResultPayloadVerificationVideoIdentificationDecisionType1,
)
from ..models.result_payload_verification_video_identification_decision_type_2_type_1 import (
    ResultPayloadVerificationVideoIdentificationDecisionType2Type1,
)
from ..models.result_payload_verification_video_identification_decision_type_3_type_1 import (
    ResultPayloadVerificationVideoIdentificationDecisionType3Type1,
)
from ..models.result_payload_verification_video_identification_identification_equivalence import (
    ResultPayloadVerificationVideoIdentificationIdentificationEquivalence,
)
from ..models.result_payload_verification_video_identification_stop_reason_type_1 import (
    ResultPayloadVerificationVideoIdentificationStopReasonType1,
)
from ..models.result_payload_verification_video_identification_stop_reason_type_2_type_1 import (
    ResultPayloadVerificationVideoIdentificationStopReasonType2Type1,
)
from ..models.result_payload_verification_video_identification_stop_reason_type_3_type_1 import (
    ResultPayloadVerificationVideoIdentificationStopReasonType3Type1,
)
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import cast, Union
from typing import Union
import datetime


T = TypeVar("T", bound="ResultPayloadVerificationVideoIdentification")


@_attrs_define
class ResultPayloadVerificationVideoIdentification:
    """Present when the workflow has Video Identification: how the call ended, never the pre-call details, photos or
    recording.

        Attributes:
            decision (Union[None, ResultPayloadVerificationVideoIdentificationDecisionType1,
                ResultPayloadVerificationVideoIdentificationDecisionType2Type1,
                ResultPayloadVerificationVideoIdentificationDecisionType3Type1, Unset]):
            stop_reason (Union[None, ResultPayloadVerificationVideoIdentificationStopReasonType1,
                ResultPayloadVerificationVideoIdentificationStopReasonType2Type1,
                ResultPayloadVerificationVideoIdentificationStopReasonType3Type1, Unset]):
            higher_risk (Union[Unset, bool]):
            equivalent_to_in_person (Union[Unset, bool]): Approved with every criterion of FINMA Circular 2016/7 Rz 5-28
                met.
            identification_equivalence (Union[Unset,
                ResultPayloadVerificationVideoIdentificationIdentificationEquivalence]): in_person when equivalent_to_in_person;
                simple_copy for any other decision (Rz 28); pending before the agent decided.
            decided_at (Union[None, Unset, datetime.datetime]):
    """

    decision: Union[
        None,
        ResultPayloadVerificationVideoIdentificationDecisionType1,
        ResultPayloadVerificationVideoIdentificationDecisionType2Type1,
        ResultPayloadVerificationVideoIdentificationDecisionType3Type1,
        Unset,
    ] = UNSET
    stop_reason: Union[
        None,
        ResultPayloadVerificationVideoIdentificationStopReasonType1,
        ResultPayloadVerificationVideoIdentificationStopReasonType2Type1,
        ResultPayloadVerificationVideoIdentificationStopReasonType3Type1,
        Unset,
    ] = UNSET
    higher_risk: Union[Unset, bool] = UNSET
    equivalent_to_in_person: Union[Unset, bool] = UNSET
    identification_equivalence: Union[
        Unset, ResultPayloadVerificationVideoIdentificationIdentificationEquivalence
    ] = UNSET
    decided_at: Union[None, Unset, datetime.datetime] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        decision: Union[None, Unset, str]
        if isinstance(self.decision, Unset):
            decision = UNSET
        elif isinstance(
            self.decision, ResultPayloadVerificationVideoIdentificationDecisionType1
        ):
            decision = self.decision.value
        elif isinstance(
            self.decision,
            ResultPayloadVerificationVideoIdentificationDecisionType2Type1,
        ):
            decision = self.decision.value
        elif isinstance(
            self.decision,
            ResultPayloadVerificationVideoIdentificationDecisionType3Type1,
        ):
            decision = self.decision.value
        else:
            decision = self.decision

        stop_reason: Union[None, Unset, str]
        if isinstance(self.stop_reason, Unset):
            stop_reason = UNSET
        elif isinstance(
            self.stop_reason,
            ResultPayloadVerificationVideoIdentificationStopReasonType1,
        ):
            stop_reason = self.stop_reason.value
        elif isinstance(
            self.stop_reason,
            ResultPayloadVerificationVideoIdentificationStopReasonType2Type1,
        ):
            stop_reason = self.stop_reason.value
        elif isinstance(
            self.stop_reason,
            ResultPayloadVerificationVideoIdentificationStopReasonType3Type1,
        ):
            stop_reason = self.stop_reason.value
        else:
            stop_reason = self.stop_reason

        higher_risk = self.higher_risk

        equivalent_to_in_person = self.equivalent_to_in_person

        identification_equivalence: Union[Unset, str] = UNSET
        if not isinstance(self.identification_equivalence, Unset):
            identification_equivalence = self.identification_equivalence.value

        decided_at: Union[None, Unset, str]
        if isinstance(self.decided_at, Unset):
            decided_at = UNSET
        elif isinstance(self.decided_at, datetime.datetime):
            decided_at = self.decided_at.isoformat()
        else:
            decided_at = self.decided_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if decision is not UNSET:
            field_dict["decision"] = decision
        if stop_reason is not UNSET:
            field_dict["stop_reason"] = stop_reason
        if higher_risk is not UNSET:
            field_dict["higher_risk"] = higher_risk
        if equivalent_to_in_person is not UNSET:
            field_dict["equivalent_to_in_person"] = equivalent_to_in_person
        if identification_equivalence is not UNSET:
            field_dict["identification_equivalence"] = identification_equivalence
        if decided_at is not UNSET:
            field_dict["decided_at"] = decided_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_decision(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationVideoIdentificationDecisionType1,
            ResultPayloadVerificationVideoIdentificationDecisionType2Type1,
            ResultPayloadVerificationVideoIdentificationDecisionType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decision_type_1 = (
                    ResultPayloadVerificationVideoIdentificationDecisionType1(data)
                )

                return decision_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decision_type_2_type_1 = (
                    ResultPayloadVerificationVideoIdentificationDecisionType2Type1(data)
                )

                return decision_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decision_type_3_type_1 = (
                    ResultPayloadVerificationVideoIdentificationDecisionType3Type1(data)
                )

                return decision_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationVideoIdentificationDecisionType1,
                    ResultPayloadVerificationVideoIdentificationDecisionType2Type1,
                    ResultPayloadVerificationVideoIdentificationDecisionType3Type1,
                    Unset,
                ],
                data,
            )

        decision = _parse_decision(d.pop("decision", UNSET))

        def _parse_stop_reason(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationVideoIdentificationStopReasonType1,
            ResultPayloadVerificationVideoIdentificationStopReasonType2Type1,
            ResultPayloadVerificationVideoIdentificationStopReasonType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                stop_reason_type_1 = (
                    ResultPayloadVerificationVideoIdentificationStopReasonType1(data)
                )

                return stop_reason_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                stop_reason_type_2_type_1 = (
                    ResultPayloadVerificationVideoIdentificationStopReasonType2Type1(
                        data
                    )
                )

                return stop_reason_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                stop_reason_type_3_type_1 = (
                    ResultPayloadVerificationVideoIdentificationStopReasonType3Type1(
                        data
                    )
                )

                return stop_reason_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationVideoIdentificationStopReasonType1,
                    ResultPayloadVerificationVideoIdentificationStopReasonType2Type1,
                    ResultPayloadVerificationVideoIdentificationStopReasonType3Type1,
                    Unset,
                ],
                data,
            )

        stop_reason = _parse_stop_reason(d.pop("stop_reason", UNSET))

        higher_risk = d.pop("higher_risk", UNSET)

        equivalent_to_in_person = d.pop("equivalent_to_in_person", UNSET)

        _identification_equivalence = d.pop("identification_equivalence", UNSET)
        identification_equivalence: Union[
            Unset, ResultPayloadVerificationVideoIdentificationIdentificationEquivalence
        ]
        if isinstance(_identification_equivalence, Unset):
            identification_equivalence = UNSET
        else:
            identification_equivalence = (
                ResultPayloadVerificationVideoIdentificationIdentificationEquivalence(
                    _identification_equivalence
                )
            )

        def _parse_decided_at(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decided_at_type_0 = isoparse(data)

                return decided_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        decided_at = _parse_decided_at(d.pop("decided_at", UNSET))

        result_payload_verification_video_identification = cls(
            decision=decision,
            stop_reason=stop_reason,
            higher_risk=higher_risk,
            equivalent_to_in_person=equivalent_to_in_person,
            identification_equivalence=identification_equivalence,
            decided_at=decided_at,
        )

        result_payload_verification_video_identification.additional_properties = d
        return result_payload_verification_video_identification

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
