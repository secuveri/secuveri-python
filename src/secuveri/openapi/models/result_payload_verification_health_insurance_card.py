from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.result_payload_verification_health_insurance_card_document_class import (
    ResultPayloadVerificationHealthInsuranceCardDocumentClass,
)
from ..models.result_payload_verification_health_insurance_card_state_type_1 import (
    ResultPayloadVerificationHealthInsuranceCardStateType1,
)
from ..models.result_payload_verification_health_insurance_card_state_type_2_type_1 import (
    ResultPayloadVerificationHealthInsuranceCardStateType2Type1,
)
from ..models.result_payload_verification_health_insurance_card_state_type_3_type_1 import (
    ResultPayloadVerificationHealthInsuranceCardStateType3Type1,
)
from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
    from ..models.result_payload_verification_health_insurance_card_checks import (
        ResultPayloadVerificationHealthInsuranceCardChecks,
    )
    from ..models.result_payload_verification_health_insurance_card_insurer_type_0 import (
        ResultPayloadVerificationHealthInsuranceCardInsurerType0,
    )


T = TypeVar("T", bound="ResultPayloadVerificationHealthInsuranceCard")


@_attrs_define
class ResultPayloadVerificationHealthInsuranceCard:
    """Present when the workflow asks for the Swiss health insurance card (KVG): its checks and insurer, without the
    holder's name, birth date or card number (those are in the dashboard). Never the AHV number. A supporting document:
    it never counts as identity.

        Attributes:
            state (Union[None, ResultPayloadVerificationHealthInsuranceCardStateType1,
                ResultPayloadVerificationHealthInsuranceCardStateType2Type1,
                ResultPayloadVerificationHealthInsuranceCardStateType3Type1, Unset]): PASS: every check passed. REVIEW: read,
                with findings. ERROR: could not be read (a review, never a decline). UPLOADED, PROCESSING or TAMPER_CHECK: the
                reader did not answer in time.
            document_class (Union[Unset, ResultPayloadVerificationHealthInsuranceCardDocumentClass]):
            is_identity_document (Union[Unset, bool]):
            findings (Union[Unset, list[str]]): CARD_NUMBER_INVALID, INSURER_UNKNOWN, CARD_EXPIRED, HOLDER_MISMATCH (these
                decline by default), SIDES_DIFFER, TAMPER_SUSPECTED, NOT_A_HEALTH_CARD, FIELDS_UNREAD, AHVN_INVALID,
                TAMPER_UNAVAILABLE, READ_FAILED, READ_TIMEOUT, HOLDER_NAME_UNREAD.
            checks (Union[Unset, ResultPayloadVerificationHealthInsuranceCardChecks]): card_number, insurer, expiry,
                sides_match, holder_match, tamper: PASS, FAIL, UNREAD or NOT_RUN (holder_match without an identity document,
                tamper while the tamper model only records).
            insurer (Union['ResultPayloadVerificationHealthInsuranceCardInsurerType0', None, Unset]):
    """

    state: Union[
        None,
        ResultPayloadVerificationHealthInsuranceCardStateType1,
        ResultPayloadVerificationHealthInsuranceCardStateType2Type1,
        ResultPayloadVerificationHealthInsuranceCardStateType3Type1,
        Unset,
    ] = UNSET
    document_class: Union[
        Unset, ResultPayloadVerificationHealthInsuranceCardDocumentClass
    ] = UNSET
    is_identity_document: Union[Unset, bool] = UNSET
    findings: Union[Unset, list[str]] = UNSET
    checks: Union[Unset, "ResultPayloadVerificationHealthInsuranceCardChecks"] = UNSET
    insurer: Union[
        "ResultPayloadVerificationHealthInsuranceCardInsurerType0", None, Unset
    ] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.result_payload_verification_health_insurance_card_checks import (
            ResultPayloadVerificationHealthInsuranceCardChecks,
        )
        from ..models.result_payload_verification_health_insurance_card_insurer_type_0 import (
            ResultPayloadVerificationHealthInsuranceCardInsurerType0,
        )

        state: Union[None, Unset, str]
        if isinstance(self.state, Unset):
            state = UNSET
        elif isinstance(
            self.state, ResultPayloadVerificationHealthInsuranceCardStateType1
        ):
            state = self.state.value
        elif isinstance(
            self.state, ResultPayloadVerificationHealthInsuranceCardStateType2Type1
        ):
            state = self.state.value
        elif isinstance(
            self.state, ResultPayloadVerificationHealthInsuranceCardStateType3Type1
        ):
            state = self.state.value
        else:
            state = self.state

        document_class: Union[Unset, str] = UNSET
        if not isinstance(self.document_class, Unset):
            document_class = self.document_class.value

        is_identity_document = self.is_identity_document

        findings: Union[Unset, list[str]] = UNSET
        if not isinstance(self.findings, Unset):
            findings = self.findings

        checks: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.checks, Unset):
            checks = self.checks.to_dict()

        insurer: Union[None, Unset, dict[str, Any]]
        if isinstance(self.insurer, Unset):
            insurer = UNSET
        elif isinstance(
            self.insurer, ResultPayloadVerificationHealthInsuranceCardInsurerType0
        ):
            insurer = self.insurer.to_dict()
        else:
            insurer = self.insurer

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if state is not UNSET:
            field_dict["state"] = state
        if document_class is not UNSET:
            field_dict["document_class"] = document_class
        if is_identity_document is not UNSET:
            field_dict["is_identity_document"] = is_identity_document
        if findings is not UNSET:
            field_dict["findings"] = findings
        if checks is not UNSET:
            field_dict["checks"] = checks
        if insurer is not UNSET:
            field_dict["insurer"] = insurer

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.result_payload_verification_health_insurance_card_checks import (
            ResultPayloadVerificationHealthInsuranceCardChecks,
        )
        from ..models.result_payload_verification_health_insurance_card_insurer_type_0 import (
            ResultPayloadVerificationHealthInsuranceCardInsurerType0,
        )

        d = dict(src_dict)

        def _parse_state(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationHealthInsuranceCardStateType1,
            ResultPayloadVerificationHealthInsuranceCardStateType2Type1,
            ResultPayloadVerificationHealthInsuranceCardStateType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_1 = ResultPayloadVerificationHealthInsuranceCardStateType1(
                    data
                )

                return state_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_2_type_1 = (
                    ResultPayloadVerificationHealthInsuranceCardStateType2Type1(data)
                )

                return state_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_3_type_1 = (
                    ResultPayloadVerificationHealthInsuranceCardStateType3Type1(data)
                )

                return state_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationHealthInsuranceCardStateType1,
                    ResultPayloadVerificationHealthInsuranceCardStateType2Type1,
                    ResultPayloadVerificationHealthInsuranceCardStateType3Type1,
                    Unset,
                ],
                data,
            )

        state = _parse_state(d.pop("state", UNSET))

        _document_class = d.pop("document_class", UNSET)
        document_class: Union[
            Unset, ResultPayloadVerificationHealthInsuranceCardDocumentClass
        ]
        if isinstance(_document_class, Unset):
            document_class = UNSET
        else:
            document_class = ResultPayloadVerificationHealthInsuranceCardDocumentClass(
                _document_class
            )

        is_identity_document = d.pop("is_identity_document", UNSET)

        findings = cast(list[str], d.pop("findings", UNSET))

        _checks = d.pop("checks", UNSET)
        checks: Union[Unset, ResultPayloadVerificationHealthInsuranceCardChecks]
        if isinstance(_checks, Unset):
            checks = UNSET
        else:
            checks = ResultPayloadVerificationHealthInsuranceCardChecks.from_dict(
                _checks
            )

        def _parse_insurer(
            data: object,
        ) -> Union[
            "ResultPayloadVerificationHealthInsuranceCardInsurerType0", None, Unset
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                insurer_type_0 = (
                    ResultPayloadVerificationHealthInsuranceCardInsurerType0.from_dict(
                        data
                    )
                )

                return insurer_type_0
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    "ResultPayloadVerificationHealthInsuranceCardInsurerType0",
                    None,
                    Unset,
                ],
                data,
            )

        insurer = _parse_insurer(d.pop("insurer", UNSET))

        result_payload_verification_health_insurance_card = cls(
            state=state,
            document_class=document_class,
            is_identity_document=is_identity_document,
            findings=findings,
            checks=checks,
            insurer=insurer,
        )

        result_payload_verification_health_insurance_card.additional_properties = d
        return result_payload_verification_health_insurance_card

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
