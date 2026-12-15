from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.result_payload_verification_identification_method_type_1 import (
    ResultPayloadVerificationIdentificationMethodType1,
)
from ..models.result_payload_verification_identification_method_type_2_type_1 import (
    ResultPayloadVerificationIdentificationMethodType2Type1,
)
from ..models.result_payload_verification_identification_method_type_3_type_1 import (
    ResultPayloadVerificationIdentificationMethodType3Type1,
)
from ..models.result_payload_verification_outcome_reason_type_1 import (
    ResultPayloadVerificationOutcomeReasonType1,
)
from ..models.result_payload_verification_outcome_reason_type_2_type_1 import (
    ResultPayloadVerificationOutcomeReasonType2Type1,
)
from ..models.result_payload_verification_outcome_reason_type_3_type_1 import (
    ResultPayloadVerificationOutcomeReasonType3Type1,
)
from ..models.result_payload_verification_sandbox_scenario import (
    ResultPayloadVerificationSandboxScenario,
)
from ..models.result_payload_verification_status import ResultPayloadVerificationStatus
from ..models.result_payload_verification_trust_level_type_1 import (
    ResultPayloadVerificationTrustLevelType1,
)
from ..models.result_payload_verification_trust_level_type_2_type_1 import (
    ResultPayloadVerificationTrustLevelType2Type1,
)
from ..models.result_payload_verification_trust_level_type_3_type_1 import (
    ResultPayloadVerificationTrustLevelType3Type1,
)
from ..models.result_payload_verification_verdict_type_1 import (
    ResultPayloadVerificationVerdictType1,
)
from ..models.result_payload_verification_verdict_type_2_type_1 import (
    ResultPayloadVerificationVerdictType2Type1,
)
from ..models.result_payload_verification_verdict_type_3_type_1 import (
    ResultPayloadVerificationVerdictType3Type1,
)
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import cast, Union
from typing import Union
import datetime

if TYPE_CHECKING:
    from ..models.result_payload_verification_ryzeid_verification import (
        ResultPayloadVerificationRyzeidVerification,
    )
    from ..models.result_payload_verification_health_insurance_card import (
        ResultPayloadVerificationHealthInsuranceCard,
    )
    from ..models.result_payload_verification_document import (
        ResultPayloadVerificationDocument,
    )
    from ..models.result_payload_verification_location_check import (
        ResultPayloadVerificationLocationCheck,
    )
    from ..models.result_payload_verification_swiss_eid import (
        ResultPayloadVerificationSwissEid,
    )
    from ..models.result_payload_verification_metadata_type_0 import (
        ResultPayloadVerificationMetadataType0,
    )
    from ..models.result_payload_verification_proof_of_address import (
        ResultPayloadVerificationProofOfAddress,
    )
    from ..models.result_payload_verification_expected_details_type_0 import (
        ResultPayloadVerificationExpectedDetailsType0,
    )
    from ..models.result_payload_verification_content_credentials import (
        ResultPayloadVerificationContentCredentials,
    )
    from ..models.result_payload_verification_video_identification import (
        ResultPayloadVerificationVideoIdentification,
    )
    from ..models.result_payload_verification_checks import (
        ResultPayloadVerificationChecks,
    )
    from ..models.result_payload_verification_beneficial_owner import (
        ResultPayloadVerificationBeneficialOwner,
    )
    from ..models.result_payload_verification_finma import (
        ResultPayloadVerificationFinma,
    )


T = TypeVar("T", bound="ResultPayloadVerification")


@_attrs_define
class ResultPayloadVerification:
    """
    Attributes:
        verification_id (Union[Unset, str]):
        session_id (Union[Unset, str]):
        workflow_id (Union[None, Unset, str]):
        vendor_data (Union[None, Unset, str]):
        metadata (Union['ResultPayloadVerificationMetadataType0', None, Unset]):
        status (Union[Unset, ResultPayloadVerificationStatus]):
        verdict (Union[None, ResultPayloadVerificationVerdictType1, ResultPayloadVerificationVerdictType2Type1,
            ResultPayloadVerificationVerdictType3Type1, Unset]):
        trust_level (Union[None, ResultPayloadVerificationTrustLevelType1,
            ResultPayloadVerificationTrustLevelType2Type1, ResultPayloadVerificationTrustLevelType3Type1, Unset]):
        outcome_reason (Union[None, ResultPayloadVerificationOutcomeReasonType1,
            ResultPayloadVerificationOutcomeReasonType2Type1, ResultPayloadVerificationOutcomeReasonType3Type1, Unset]): Why
            the verification was held, rejected by a workflow setting, or could not finish.
        identification_method (Union[None, ResultPayloadVerificationIdentificationMethodType1,
            ResultPayloadVerificationIdentificationMethodType2Type1,
            ResultPayloadVerificationIdentificationMethodType3Type1, Unset]): How the person was identified. swiss_eid: the
            Swiss e-ID from the swiyu wallet replaced the document and a liveness selfie was matched against its portrait.
            swiss_eid_age: only the e-ID's age attribute was disclosed; nobody is identified.
        swiss_eid (Union[Unset, ResultPayloadVerificationSwissEid]): Present when the Swiss e-ID was presented.
            Provenance only: the disclosed attributes stay in the full report.
        expected_details (Union['ResultPayloadVerificationExpectedDetailsType0', None, Unset]): Per field: match,
            mismatch or unavailable.
        ryzeid_verification (Union[Unset, ResultPayloadVerificationRyzeidVerification]): Result of the workflow's RyzeID
            account-control check, when settled. PAD is advisory and preserves its measured or unavailable state.
        document (Union[Unset, ResultPayloadVerificationDocument]):
        checks (Union[Unset, ResultPayloadVerificationChecks]):
        completed_at (Union[None, Unset, datetime.datetime]):
        content_credentials (Union[Unset, ResultPayloadVerificationContentCredentials]): Present when the workflow
            checks Content Credentials (C2PA) (identity-document option, or the proof-of-address option of older workflows).
            One entry per checked image: the document photos and the uploaded proof of address.
        beneficial_owner (Union[Unset, ResultPayloadVerificationBeneficialOwner]): Present when the workflow has the
            beneficial owner declaration step (FINMA Circular 2016/7 Rz 48). The beneficial owner's own details are in the
            FINMA record and the dashboard, not here.
        finma (Union[Unset, ResultPayloadVerificationFinma]): Present for workflows with the FINMA online identification
            profile.
        health_insurance_card (Union[Unset, ResultPayloadVerificationHealthInsuranceCard]): Present when the workflow
            asks for the Swiss health insurance card (KVG): its checks and insurer, without the holder's name, birth date or
            card number (those are in the dashboard). Never the AHV number. A supporting document: it never counts as
            identity.
        video_identification (Union[Unset, ResultPayloadVerificationVideoIdentification]): Present when the workflow has
            Video Identification: how the call ended, never the pre-call details, photos or recording.
        location_check (Union[Unset, ResultPayloadVerificationLocationCheck]): Present when the workflow has Location
            Check: the decision, without the area or the reading.
        proof_of_address (Union[Unset, ResultPayloadVerificationProofOfAddress]): Present when the workflow asks for a
            proof of address: what the reader concluded, without the name, address or issuer it read (those are in the
            dashboard). The reader never approves a document on its own.
        sandbox_scenario (Union[Unset, ResultPayloadVerificationSandboxScenario]): Present only when a sandbox scenario
            produced this result.
    """

    verification_id: Union[Unset, str] = UNSET
    session_id: Union[Unset, str] = UNSET
    workflow_id: Union[None, Unset, str] = UNSET
    vendor_data: Union[None, Unset, str] = UNSET
    metadata: Union["ResultPayloadVerificationMetadataType0", None, Unset] = UNSET
    status: Union[Unset, ResultPayloadVerificationStatus] = UNSET
    verdict: Union[
        None,
        ResultPayloadVerificationVerdictType1,
        ResultPayloadVerificationVerdictType2Type1,
        ResultPayloadVerificationVerdictType3Type1,
        Unset,
    ] = UNSET
    trust_level: Union[
        None,
        ResultPayloadVerificationTrustLevelType1,
        ResultPayloadVerificationTrustLevelType2Type1,
        ResultPayloadVerificationTrustLevelType3Type1,
        Unset,
    ] = UNSET
    outcome_reason: Union[
        None,
        ResultPayloadVerificationOutcomeReasonType1,
        ResultPayloadVerificationOutcomeReasonType2Type1,
        ResultPayloadVerificationOutcomeReasonType3Type1,
        Unset,
    ] = UNSET
    identification_method: Union[
        None,
        ResultPayloadVerificationIdentificationMethodType1,
        ResultPayloadVerificationIdentificationMethodType2Type1,
        ResultPayloadVerificationIdentificationMethodType3Type1,
        Unset,
    ] = UNSET
    swiss_eid: Union[Unset, "ResultPayloadVerificationSwissEid"] = UNSET
    expected_details: Union[
        "ResultPayloadVerificationExpectedDetailsType0", None, Unset
    ] = UNSET
    ryzeid_verification: Union[Unset, "ResultPayloadVerificationRyzeidVerification"] = (
        UNSET
    )
    document: Union[Unset, "ResultPayloadVerificationDocument"] = UNSET
    checks: Union[Unset, "ResultPayloadVerificationChecks"] = UNSET
    completed_at: Union[None, Unset, datetime.datetime] = UNSET
    content_credentials: Union[Unset, "ResultPayloadVerificationContentCredentials"] = (
        UNSET
    )
    beneficial_owner: Union[Unset, "ResultPayloadVerificationBeneficialOwner"] = UNSET
    finma: Union[Unset, "ResultPayloadVerificationFinma"] = UNSET
    health_insurance_card: Union[
        Unset, "ResultPayloadVerificationHealthInsuranceCard"
    ] = UNSET
    video_identification: Union[
        Unset, "ResultPayloadVerificationVideoIdentification"
    ] = UNSET
    location_check: Union[Unset, "ResultPayloadVerificationLocationCheck"] = UNSET
    proof_of_address: Union[Unset, "ResultPayloadVerificationProofOfAddress"] = UNSET
    sandbox_scenario: Union[Unset, ResultPayloadVerificationSandboxScenario] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.result_payload_verification_ryzeid_verification import (
            ResultPayloadVerificationRyzeidVerification,
        )
        from ..models.result_payload_verification_health_insurance_card import (
            ResultPayloadVerificationHealthInsuranceCard,
        )
        from ..models.result_payload_verification_document import (
            ResultPayloadVerificationDocument,
        )
        from ..models.result_payload_verification_location_check import (
            ResultPayloadVerificationLocationCheck,
        )
        from ..models.result_payload_verification_swiss_eid import (
            ResultPayloadVerificationSwissEid,
        )
        from ..models.result_payload_verification_metadata_type_0 import (
            ResultPayloadVerificationMetadataType0,
        )
        from ..models.result_payload_verification_proof_of_address import (
            ResultPayloadVerificationProofOfAddress,
        )
        from ..models.result_payload_verification_expected_details_type_0 import (
            ResultPayloadVerificationExpectedDetailsType0,
        )
        from ..models.result_payload_verification_content_credentials import (
            ResultPayloadVerificationContentCredentials,
        )
        from ..models.result_payload_verification_video_identification import (
            ResultPayloadVerificationVideoIdentification,
        )
        from ..models.result_payload_verification_checks import (
            ResultPayloadVerificationChecks,
        )
        from ..models.result_payload_verification_beneficial_owner import (
            ResultPayloadVerificationBeneficialOwner,
        )
        from ..models.result_payload_verification_finma import (
            ResultPayloadVerificationFinma,
        )

        verification_id = self.verification_id

        session_id = self.session_id

        workflow_id: Union[None, Unset, str]
        if isinstance(self.workflow_id, Unset):
            workflow_id = UNSET
        else:
            workflow_id = self.workflow_id

        vendor_data: Union[None, Unset, str]
        if isinstance(self.vendor_data, Unset):
            vendor_data = UNSET
        else:
            vendor_data = self.vendor_data

        metadata: Union[None, Unset, dict[str, Any]]
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, ResultPayloadVerificationMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        verdict: Union[None, Unset, str]
        if isinstance(self.verdict, Unset):
            verdict = UNSET
        elif isinstance(self.verdict, ResultPayloadVerificationVerdictType1):
            verdict = self.verdict.value
        elif isinstance(self.verdict, ResultPayloadVerificationVerdictType2Type1):
            verdict = self.verdict.value
        elif isinstance(self.verdict, ResultPayloadVerificationVerdictType3Type1):
            verdict = self.verdict.value
        else:
            verdict = self.verdict

        trust_level: Union[None, Unset, str]
        if isinstance(self.trust_level, Unset):
            trust_level = UNSET
        elif isinstance(self.trust_level, ResultPayloadVerificationTrustLevelType1):
            trust_level = self.trust_level.value
        elif isinstance(
            self.trust_level, ResultPayloadVerificationTrustLevelType2Type1
        ):
            trust_level = self.trust_level.value
        elif isinstance(
            self.trust_level, ResultPayloadVerificationTrustLevelType3Type1
        ):
            trust_level = self.trust_level.value
        else:
            trust_level = self.trust_level

        outcome_reason: Union[None, Unset, str]
        if isinstance(self.outcome_reason, Unset):
            outcome_reason = UNSET
        elif isinstance(
            self.outcome_reason, ResultPayloadVerificationOutcomeReasonType1
        ):
            outcome_reason = self.outcome_reason.value
        elif isinstance(
            self.outcome_reason, ResultPayloadVerificationOutcomeReasonType2Type1
        ):
            outcome_reason = self.outcome_reason.value
        elif isinstance(
            self.outcome_reason, ResultPayloadVerificationOutcomeReasonType3Type1
        ):
            outcome_reason = self.outcome_reason.value
        else:
            outcome_reason = self.outcome_reason

        identification_method: Union[None, Unset, str]
        if isinstance(self.identification_method, Unset):
            identification_method = UNSET
        elif isinstance(
            self.identification_method,
            ResultPayloadVerificationIdentificationMethodType1,
        ):
            identification_method = self.identification_method.value
        elif isinstance(
            self.identification_method,
            ResultPayloadVerificationIdentificationMethodType2Type1,
        ):
            identification_method = self.identification_method.value
        elif isinstance(
            self.identification_method,
            ResultPayloadVerificationIdentificationMethodType3Type1,
        ):
            identification_method = self.identification_method.value
        else:
            identification_method = self.identification_method

        swiss_eid: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.swiss_eid, Unset):
            swiss_eid = self.swiss_eid.to_dict()

        expected_details: Union[None, Unset, dict[str, Any]]
        if isinstance(self.expected_details, Unset):
            expected_details = UNSET
        elif isinstance(
            self.expected_details, ResultPayloadVerificationExpectedDetailsType0
        ):
            expected_details = self.expected_details.to_dict()
        else:
            expected_details = self.expected_details

        ryzeid_verification: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.ryzeid_verification, Unset):
            ryzeid_verification = self.ryzeid_verification.to_dict()

        document: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.document, Unset):
            document = self.document.to_dict()

        checks: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.checks, Unset):
            checks = self.checks.to_dict()

        completed_at: Union[None, Unset, str]
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        content_credentials: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.content_credentials, Unset):
            content_credentials = self.content_credentials.to_dict()

        beneficial_owner: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.beneficial_owner, Unset):
            beneficial_owner = self.beneficial_owner.to_dict()

        finma: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.finma, Unset):
            finma = self.finma.to_dict()

        health_insurance_card: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.health_insurance_card, Unset):
            health_insurance_card = self.health_insurance_card.to_dict()

        video_identification: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.video_identification, Unset):
            video_identification = self.video_identification.to_dict()

        location_check: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.location_check, Unset):
            location_check = self.location_check.to_dict()

        proof_of_address: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.proof_of_address, Unset):
            proof_of_address = self.proof_of_address.to_dict()

        sandbox_scenario: Union[Unset, str] = UNSET
        if not isinstance(self.sandbox_scenario, Unset):
            sandbox_scenario = self.sandbox_scenario.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if verification_id is not UNSET:
            field_dict["verification_id"] = verification_id
        if session_id is not UNSET:
            field_dict["session_id"] = session_id
        if workflow_id is not UNSET:
            field_dict["workflow_id"] = workflow_id
        if vendor_data is not UNSET:
            field_dict["vendor_data"] = vendor_data
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if status is not UNSET:
            field_dict["status"] = status
        if verdict is not UNSET:
            field_dict["verdict"] = verdict
        if trust_level is not UNSET:
            field_dict["trust_level"] = trust_level
        if outcome_reason is not UNSET:
            field_dict["outcome_reason"] = outcome_reason
        if identification_method is not UNSET:
            field_dict["identification_method"] = identification_method
        if swiss_eid is not UNSET:
            field_dict["swiss_eid"] = swiss_eid
        if expected_details is not UNSET:
            field_dict["expected_details"] = expected_details
        if ryzeid_verification is not UNSET:
            field_dict["ryzeid_verification"] = ryzeid_verification
        if document is not UNSET:
            field_dict["document"] = document
        if checks is not UNSET:
            field_dict["checks"] = checks
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at
        if content_credentials is not UNSET:
            field_dict["content_credentials"] = content_credentials
        if beneficial_owner is not UNSET:
            field_dict["beneficial_owner"] = beneficial_owner
        if finma is not UNSET:
            field_dict["finma"] = finma
        if health_insurance_card is not UNSET:
            field_dict["health_insurance_card"] = health_insurance_card
        if video_identification is not UNSET:
            field_dict["video_identification"] = video_identification
        if location_check is not UNSET:
            field_dict["location_check"] = location_check
        if proof_of_address is not UNSET:
            field_dict["proof_of_address"] = proof_of_address
        if sandbox_scenario is not UNSET:
            field_dict["sandbox_scenario"] = sandbox_scenario

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.result_payload_verification_ryzeid_verification import (
            ResultPayloadVerificationRyzeidVerification,
        )
        from ..models.result_payload_verification_health_insurance_card import (
            ResultPayloadVerificationHealthInsuranceCard,
        )
        from ..models.result_payload_verification_document import (
            ResultPayloadVerificationDocument,
        )
        from ..models.result_payload_verification_location_check import (
            ResultPayloadVerificationLocationCheck,
        )
        from ..models.result_payload_verification_swiss_eid import (
            ResultPayloadVerificationSwissEid,
        )
        from ..models.result_payload_verification_metadata_type_0 import (
            ResultPayloadVerificationMetadataType0,
        )
        from ..models.result_payload_verification_proof_of_address import (
            ResultPayloadVerificationProofOfAddress,
        )
        from ..models.result_payload_verification_expected_details_type_0 import (
            ResultPayloadVerificationExpectedDetailsType0,
        )
        from ..models.result_payload_verification_content_credentials import (
            ResultPayloadVerificationContentCredentials,
        )
        from ..models.result_payload_verification_video_identification import (
            ResultPayloadVerificationVideoIdentification,
        )
        from ..models.result_payload_verification_checks import (
            ResultPayloadVerificationChecks,
        )
        from ..models.result_payload_verification_beneficial_owner import (
            ResultPayloadVerificationBeneficialOwner,
        )
        from ..models.result_payload_verification_finma import (
            ResultPayloadVerificationFinma,
        )

        d = dict(src_dict)
        verification_id = d.pop("verification_id", UNSET)

        session_id = d.pop("session_id", UNSET)

        def _parse_workflow_id(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        workflow_id = _parse_workflow_id(d.pop("workflow_id", UNSET))

        def _parse_vendor_data(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        vendor_data = _parse_vendor_data(d.pop("vendor_data", UNSET))

        def _parse_metadata(
            data: object,
        ) -> Union["ResultPayloadVerificationMetadataType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = ResultPayloadVerificationMetadataType0.from_dict(data)

                return metadata_type_0
            except:  # noqa: E722
                pass
            return cast(
                Union["ResultPayloadVerificationMetadataType0", None, Unset], data
            )

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        _status = d.pop("status", UNSET)
        status: Union[Unset, ResultPayloadVerificationStatus]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ResultPayloadVerificationStatus(_status)

        def _parse_verdict(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationVerdictType1,
            ResultPayloadVerificationVerdictType2Type1,
            ResultPayloadVerificationVerdictType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verdict_type_1 = ResultPayloadVerificationVerdictType1(data)

                return verdict_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verdict_type_2_type_1 = ResultPayloadVerificationVerdictType2Type1(data)

                return verdict_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verdict_type_3_type_1 = ResultPayloadVerificationVerdictType3Type1(data)

                return verdict_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationVerdictType1,
                    ResultPayloadVerificationVerdictType2Type1,
                    ResultPayloadVerificationVerdictType3Type1,
                    Unset,
                ],
                data,
            )

        verdict = _parse_verdict(d.pop("verdict", UNSET))

        def _parse_trust_level(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationTrustLevelType1,
            ResultPayloadVerificationTrustLevelType2Type1,
            ResultPayloadVerificationTrustLevelType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trust_level_type_1 = ResultPayloadVerificationTrustLevelType1(data)

                return trust_level_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trust_level_type_2_type_1 = (
                    ResultPayloadVerificationTrustLevelType2Type1(data)
                )

                return trust_level_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trust_level_type_3_type_1 = (
                    ResultPayloadVerificationTrustLevelType3Type1(data)
                )

                return trust_level_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationTrustLevelType1,
                    ResultPayloadVerificationTrustLevelType2Type1,
                    ResultPayloadVerificationTrustLevelType3Type1,
                    Unset,
                ],
                data,
            )

        trust_level = _parse_trust_level(d.pop("trust_level", UNSET))

        def _parse_outcome_reason(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationOutcomeReasonType1,
            ResultPayloadVerificationOutcomeReasonType2Type1,
            ResultPayloadVerificationOutcomeReasonType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_reason_type_1 = ResultPayloadVerificationOutcomeReasonType1(
                    data
                )

                return outcome_reason_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_reason_type_2_type_1 = (
                    ResultPayloadVerificationOutcomeReasonType2Type1(data)
                )

                return outcome_reason_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_reason_type_3_type_1 = (
                    ResultPayloadVerificationOutcomeReasonType3Type1(data)
                )

                return outcome_reason_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationOutcomeReasonType1,
                    ResultPayloadVerificationOutcomeReasonType2Type1,
                    ResultPayloadVerificationOutcomeReasonType3Type1,
                    Unset,
                ],
                data,
            )

        outcome_reason = _parse_outcome_reason(d.pop("outcome_reason", UNSET))

        def _parse_identification_method(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationIdentificationMethodType1,
            ResultPayloadVerificationIdentificationMethodType2Type1,
            ResultPayloadVerificationIdentificationMethodType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                identification_method_type_1 = (
                    ResultPayloadVerificationIdentificationMethodType1(data)
                )

                return identification_method_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                identification_method_type_2_type_1 = (
                    ResultPayloadVerificationIdentificationMethodType2Type1(data)
                )

                return identification_method_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                identification_method_type_3_type_1 = (
                    ResultPayloadVerificationIdentificationMethodType3Type1(data)
                )

                return identification_method_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationIdentificationMethodType1,
                    ResultPayloadVerificationIdentificationMethodType2Type1,
                    ResultPayloadVerificationIdentificationMethodType3Type1,
                    Unset,
                ],
                data,
            )

        identification_method = _parse_identification_method(
            d.pop("identification_method", UNSET)
        )

        _swiss_eid = d.pop("swiss_eid", UNSET)
        swiss_eid: Union[Unset, ResultPayloadVerificationSwissEid]
        if isinstance(_swiss_eid, Unset):
            swiss_eid = UNSET
        else:
            swiss_eid = ResultPayloadVerificationSwissEid.from_dict(_swiss_eid)

        def _parse_expected_details(
            data: object,
        ) -> Union["ResultPayloadVerificationExpectedDetailsType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                expected_details_type_0 = (
                    ResultPayloadVerificationExpectedDetailsType0.from_dict(data)
                )

                return expected_details_type_0
            except:  # noqa: E722
                pass
            return cast(
                Union["ResultPayloadVerificationExpectedDetailsType0", None, Unset],
                data,
            )

        expected_details = _parse_expected_details(d.pop("expected_details", UNSET))

        _ryzeid_verification = d.pop("ryzeid_verification", UNSET)
        ryzeid_verification: Union[Unset, ResultPayloadVerificationRyzeidVerification]
        if isinstance(_ryzeid_verification, Unset):
            ryzeid_verification = UNSET
        else:
            ryzeid_verification = ResultPayloadVerificationRyzeidVerification.from_dict(
                _ryzeid_verification
            )

        _document = d.pop("document", UNSET)
        document: Union[Unset, ResultPayloadVerificationDocument]
        if isinstance(_document, Unset):
            document = UNSET
        else:
            document = ResultPayloadVerificationDocument.from_dict(_document)

        _checks = d.pop("checks", UNSET)
        checks: Union[Unset, ResultPayloadVerificationChecks]
        if isinstance(_checks, Unset):
            checks = UNSET
        else:
            checks = ResultPayloadVerificationChecks.from_dict(_checks)

        def _parse_completed_at(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = isoparse(data)

                return completed_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        completed_at = _parse_completed_at(d.pop("completed_at", UNSET))

        _content_credentials = d.pop("content_credentials", UNSET)
        content_credentials: Union[Unset, ResultPayloadVerificationContentCredentials]
        if isinstance(_content_credentials, Unset):
            content_credentials = UNSET
        else:
            content_credentials = ResultPayloadVerificationContentCredentials.from_dict(
                _content_credentials
            )

        _beneficial_owner = d.pop("beneficial_owner", UNSET)
        beneficial_owner: Union[Unset, ResultPayloadVerificationBeneficialOwner]
        if isinstance(_beneficial_owner, Unset):
            beneficial_owner = UNSET
        else:
            beneficial_owner = ResultPayloadVerificationBeneficialOwner.from_dict(
                _beneficial_owner
            )

        _finma = d.pop("finma", UNSET)
        finma: Union[Unset, ResultPayloadVerificationFinma]
        if isinstance(_finma, Unset):
            finma = UNSET
        else:
            finma = ResultPayloadVerificationFinma.from_dict(_finma)

        _health_insurance_card = d.pop("health_insurance_card", UNSET)
        health_insurance_card: Union[
            Unset, ResultPayloadVerificationHealthInsuranceCard
        ]
        if isinstance(_health_insurance_card, Unset):
            health_insurance_card = UNSET
        else:
            health_insurance_card = (
                ResultPayloadVerificationHealthInsuranceCard.from_dict(
                    _health_insurance_card
                )
            )

        _video_identification = d.pop("video_identification", UNSET)
        video_identification: Union[Unset, ResultPayloadVerificationVideoIdentification]
        if isinstance(_video_identification, Unset):
            video_identification = UNSET
        else:
            video_identification = (
                ResultPayloadVerificationVideoIdentification.from_dict(
                    _video_identification
                )
            )

        _location_check = d.pop("location_check", UNSET)
        location_check: Union[Unset, ResultPayloadVerificationLocationCheck]
        if isinstance(_location_check, Unset):
            location_check = UNSET
        else:
            location_check = ResultPayloadVerificationLocationCheck.from_dict(
                _location_check
            )

        _proof_of_address = d.pop("proof_of_address", UNSET)
        proof_of_address: Union[Unset, ResultPayloadVerificationProofOfAddress]
        if isinstance(_proof_of_address, Unset):
            proof_of_address = UNSET
        else:
            proof_of_address = ResultPayloadVerificationProofOfAddress.from_dict(
                _proof_of_address
            )

        _sandbox_scenario = d.pop("sandbox_scenario", UNSET)
        sandbox_scenario: Union[Unset, ResultPayloadVerificationSandboxScenario]
        if isinstance(_sandbox_scenario, Unset):
            sandbox_scenario = UNSET
        else:
            sandbox_scenario = ResultPayloadVerificationSandboxScenario(
                _sandbox_scenario
            )

        result_payload_verification = cls(
            verification_id=verification_id,
            session_id=session_id,
            workflow_id=workflow_id,
            vendor_data=vendor_data,
            metadata=metadata,
            status=status,
            verdict=verdict,
            trust_level=trust_level,
            outcome_reason=outcome_reason,
            identification_method=identification_method,
            swiss_eid=swiss_eid,
            expected_details=expected_details,
            ryzeid_verification=ryzeid_verification,
            document=document,
            checks=checks,
            completed_at=completed_at,
            content_credentials=content_credentials,
            beneficial_owner=beneficial_owner,
            finma=finma,
            health_insurance_card=health_insurance_card,
            video_identification=video_identification,
            location_check=location_check,
            proof_of_address=proof_of_address,
            sandbox_scenario=sandbox_scenario,
        )

        result_payload_verification.additional_properties = d
        return result_payload_verification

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
