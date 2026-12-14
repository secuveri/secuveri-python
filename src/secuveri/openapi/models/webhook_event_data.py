from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_event_data_decision_type_1 import WebhookEventDataDecisionType1
from ..models.webhook_event_data_decision_type_2_type_1 import (
    WebhookEventDataDecisionType2Type1,
)
from ..models.webhook_event_data_decision_type_3_type_1 import (
    WebhookEventDataDecisionType3Type1,
)
from ..models.webhook_event_data_identification_method_type_1 import (
    WebhookEventDataIdentificationMethodType1,
)
from ..models.webhook_event_data_identification_method_type_2_type_1 import (
    WebhookEventDataIdentificationMethodType2Type1,
)
from ..models.webhook_event_data_identification_method_type_3_type_1 import (
    WebhookEventDataIdentificationMethodType3Type1,
)
from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
    from ..models.webhook_event_data_metadata_type_0 import (
        WebhookEventDataMetadataType0,
    )


T = TypeVar("T", bound="WebhookEventData")


@_attrs_define
class WebhookEventData:
    """
    Attributes:
        verification_id (Union[None, Unset, str]):
        session_id (Union[None, Unset, str]):
        workflow_id (Union[None, Unset, str]):
        vendor_data (Union[None, Unset, str]):
        metadata (Union['WebhookEventDataMetadataType0', None, Unset]):
        status (Union[None, Unset, str]):
        verdict (Union[None, Unset, str]):
        decision (Union[None, Unset, WebhookEventDataDecisionType1, WebhookEventDataDecisionType2Type1,
            WebhookEventDataDecisionType3Type1]): verification.reviewed and kyb_case.reviewed only.
        manual_override (Union[Unset, bool]):
        identification_method (Union[None, Unset, WebhookEventDataIdentificationMethodType1,
            WebhookEventDataIdentificationMethodType2Type1, WebhookEventDataIdentificationMethodType3Type1]): How the person
            was identified, once the verification has a report.
        swiss_eid_beta (Union[Unset, bool]): true when the result rests on a swiyu beta credential, which is not a proof
            of identity.
        test (Union[Unset, bool]):
        kyb_case_id (Union[Unset, str]): kyb_case.* events only; verification_id and session_id are null.
        check_id (Union[Unset, str]): Standalone check events only.
        product (Union[Unset, str]): Standalone check events only.
    """

    verification_id: Union[None, Unset, str] = UNSET
    session_id: Union[None, Unset, str] = UNSET
    workflow_id: Union[None, Unset, str] = UNSET
    vendor_data: Union[None, Unset, str] = UNSET
    metadata: Union["WebhookEventDataMetadataType0", None, Unset] = UNSET
    status: Union[None, Unset, str] = UNSET
    verdict: Union[None, Unset, str] = UNSET
    decision: Union[
        None,
        Unset,
        WebhookEventDataDecisionType1,
        WebhookEventDataDecisionType2Type1,
        WebhookEventDataDecisionType3Type1,
    ] = UNSET
    manual_override: Union[Unset, bool] = UNSET
    identification_method: Union[
        None,
        Unset,
        WebhookEventDataIdentificationMethodType1,
        WebhookEventDataIdentificationMethodType2Type1,
        WebhookEventDataIdentificationMethodType3Type1,
    ] = UNSET
    swiss_eid_beta: Union[Unset, bool] = UNSET
    test: Union[Unset, bool] = UNSET
    kyb_case_id: Union[Unset, str] = UNSET
    check_id: Union[Unset, str] = UNSET
    product: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.webhook_event_data_metadata_type_0 import (
            WebhookEventDataMetadataType0,
        )

        verification_id: Union[None, Unset, str]
        if isinstance(self.verification_id, Unset):
            verification_id = UNSET
        else:
            verification_id = self.verification_id

        session_id: Union[None, Unset, str]
        if isinstance(self.session_id, Unset):
            session_id = UNSET
        else:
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
        elif isinstance(self.metadata, WebhookEventDataMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        status: Union[None, Unset, str]
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        verdict: Union[None, Unset, str]
        if isinstance(self.verdict, Unset):
            verdict = UNSET
        else:
            verdict = self.verdict

        decision: Union[None, Unset, str]
        if isinstance(self.decision, Unset):
            decision = UNSET
        elif isinstance(self.decision, WebhookEventDataDecisionType1):
            decision = self.decision.value
        elif isinstance(self.decision, WebhookEventDataDecisionType2Type1):
            decision = self.decision.value
        elif isinstance(self.decision, WebhookEventDataDecisionType3Type1):
            decision = self.decision.value
        else:
            decision = self.decision

        manual_override = self.manual_override

        identification_method: Union[None, Unset, str]
        if isinstance(self.identification_method, Unset):
            identification_method = UNSET
        elif isinstance(
            self.identification_method, WebhookEventDataIdentificationMethodType1
        ):
            identification_method = self.identification_method.value
        elif isinstance(
            self.identification_method, WebhookEventDataIdentificationMethodType2Type1
        ):
            identification_method = self.identification_method.value
        elif isinstance(
            self.identification_method, WebhookEventDataIdentificationMethodType3Type1
        ):
            identification_method = self.identification_method.value
        else:
            identification_method = self.identification_method

        swiss_eid_beta = self.swiss_eid_beta

        test = self.test

        kyb_case_id = self.kyb_case_id

        check_id = self.check_id

        product = self.product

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
        if decision is not UNSET:
            field_dict["decision"] = decision
        if manual_override is not UNSET:
            field_dict["manual_override"] = manual_override
        if identification_method is not UNSET:
            field_dict["identification_method"] = identification_method
        if swiss_eid_beta is not UNSET:
            field_dict["swiss_eid_beta"] = swiss_eid_beta
        if test is not UNSET:
            field_dict["test"] = test
        if kyb_case_id is not UNSET:
            field_dict["kyb_case_id"] = kyb_case_id
        if check_id is not UNSET:
            field_dict["check_id"] = check_id
        if product is not UNSET:
            field_dict["product"] = product

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_event_data_metadata_type_0 import (
            WebhookEventDataMetadataType0,
        )

        d = dict(src_dict)

        def _parse_verification_id(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        verification_id = _parse_verification_id(d.pop("verification_id", UNSET))

        def _parse_session_id(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        session_id = _parse_session_id(d.pop("session_id", UNSET))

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
        ) -> Union["WebhookEventDataMetadataType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = WebhookEventDataMetadataType0.from_dict(data)

                return metadata_type_0
            except:  # noqa: E722
                pass
            return cast(Union["WebhookEventDataMetadataType0", None, Unset], data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        def _parse_status(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_verdict(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        verdict = _parse_verdict(d.pop("verdict", UNSET))

        def _parse_decision(
            data: object,
        ) -> Union[
            None,
            Unset,
            WebhookEventDataDecisionType1,
            WebhookEventDataDecisionType2Type1,
            WebhookEventDataDecisionType3Type1,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decision_type_1 = WebhookEventDataDecisionType1(data)

                return decision_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decision_type_2_type_1 = WebhookEventDataDecisionType2Type1(data)

                return decision_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decision_type_3_type_1 = WebhookEventDataDecisionType3Type1(data)

                return decision_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    Unset,
                    WebhookEventDataDecisionType1,
                    WebhookEventDataDecisionType2Type1,
                    WebhookEventDataDecisionType3Type1,
                ],
                data,
            )

        decision = _parse_decision(d.pop("decision", UNSET))

        manual_override = d.pop("manual_override", UNSET)

        def _parse_identification_method(
            data: object,
        ) -> Union[
            None,
            Unset,
            WebhookEventDataIdentificationMethodType1,
            WebhookEventDataIdentificationMethodType2Type1,
            WebhookEventDataIdentificationMethodType3Type1,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                identification_method_type_1 = (
                    WebhookEventDataIdentificationMethodType1(data)
                )

                return identification_method_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                identification_method_type_2_type_1 = (
                    WebhookEventDataIdentificationMethodType2Type1(data)
                )

                return identification_method_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                identification_method_type_3_type_1 = (
                    WebhookEventDataIdentificationMethodType3Type1(data)
                )

                return identification_method_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    Unset,
                    WebhookEventDataIdentificationMethodType1,
                    WebhookEventDataIdentificationMethodType2Type1,
                    WebhookEventDataIdentificationMethodType3Type1,
                ],
                data,
            )

        identification_method = _parse_identification_method(
            d.pop("identification_method", UNSET)
        )

        swiss_eid_beta = d.pop("swiss_eid_beta", UNSET)

        test = d.pop("test", UNSET)

        kyb_case_id = d.pop("kyb_case_id", UNSET)

        check_id = d.pop("check_id", UNSET)

        product = d.pop("product", UNSET)

        webhook_event_data = cls(
            verification_id=verification_id,
            session_id=session_id,
            workflow_id=workflow_id,
            vendor_data=vendor_data,
            metadata=metadata,
            status=status,
            verdict=verdict,
            decision=decision,
            manual_override=manual_override,
            identification_method=identification_method,
            swiss_eid_beta=swiss_eid_beta,
            test=test,
            kyb_case_id=kyb_case_id,
            check_id=check_id,
            product=product,
        )

        webhook_event_data.additional_properties = d
        return webhook_event_data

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
