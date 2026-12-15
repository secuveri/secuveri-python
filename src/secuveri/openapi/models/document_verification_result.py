from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.document_verification_result_decision import (
    DocumentVerificationResultDecision,
)
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import cast, Union
from typing import Union
from uuid import UUID
import datetime

if TYPE_CHECKING:
    from ..models.document_verification_result_fields import (
        DocumentVerificationResultFields,
    )
    from ..models.document_verification_result_mrz_type_0 import (
        DocumentVerificationResultMrzType0,
    )
    from ..models.document_verification_result_document import (
        DocumentVerificationResultDocument,
    )
    from ..models.document_verification_result_authenticity_type_0 import (
        DocumentVerificationResultAuthenticityType0,
    )
    from ..models.document_verification_result_fraud import (
        DocumentVerificationResultFraud,
    )


T = TypeVar("T", bound="DocumentVerificationResult")


@_attrs_define
class DocumentVerificationResult:
    """
    Attributes:
        check_id (Union[Unset, UUID]):
        product (Union[Unset, str]):
        environment (Union[None, Unset, str]):
        sandbox (Union[Unset, bool]):
        checked_at (Union[Unset, datetime.datetime]):
        reference_id (Union[Unset, str]):
        signed_result (Union[Unset, str]): The same answer as an ES256 JWS, verifiable with /.well-known/jwks.json.
        decision (Union[Unset, DocumentVerificationResultDecision]):
        outcome (Union[None, Unset, str]):
        reason (Union[None, Unset, str]):
        document (Union[Unset, DocumentVerificationResultDocument]):
        fields (Union[Unset, DocumentVerificationResultFields]): given_names, surname, document_number, date_of_birth,
            expiration_date, nationality, sex, issuing_country.
        mrz (Union['DocumentVerificationResultMrzType0', None, Unset]): The MRZ fields and their check-digit results.
        fraud (Union[Unset, DocumentVerificationResultFraud]):
        authenticity (Union['DocumentVerificationResultAuthenticityType0', None, Unset]):
        checks_not_run (Union[Unset, list[str]]):
    """

    check_id: Union[Unset, UUID] = UNSET
    product: Union[Unset, str] = UNSET
    environment: Union[None, Unset, str] = UNSET
    sandbox: Union[Unset, bool] = UNSET
    checked_at: Union[Unset, datetime.datetime] = UNSET
    reference_id: Union[Unset, str] = UNSET
    signed_result: Union[Unset, str] = UNSET
    decision: Union[Unset, DocumentVerificationResultDecision] = UNSET
    outcome: Union[None, Unset, str] = UNSET
    reason: Union[None, Unset, str] = UNSET
    document: Union[Unset, "DocumentVerificationResultDocument"] = UNSET
    fields: Union[Unset, "DocumentVerificationResultFields"] = UNSET
    mrz: Union["DocumentVerificationResultMrzType0", None, Unset] = UNSET
    fraud: Union[Unset, "DocumentVerificationResultFraud"] = UNSET
    authenticity: Union["DocumentVerificationResultAuthenticityType0", None, Unset] = (
        UNSET
    )
    checks_not_run: Union[Unset, list[str]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.document_verification_result_fields import (
            DocumentVerificationResultFields,
        )
        from ..models.document_verification_result_mrz_type_0 import (
            DocumentVerificationResultMrzType0,
        )
        from ..models.document_verification_result_document import (
            DocumentVerificationResultDocument,
        )
        from ..models.document_verification_result_authenticity_type_0 import (
            DocumentVerificationResultAuthenticityType0,
        )
        from ..models.document_verification_result_fraud import (
            DocumentVerificationResultFraud,
        )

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

        outcome: Union[None, Unset, str]
        if isinstance(self.outcome, Unset):
            outcome = UNSET
        else:
            outcome = self.outcome

        reason: Union[None, Unset, str]
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        document: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.document, Unset):
            document = self.document.to_dict()

        fields: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.fields, Unset):
            fields = self.fields.to_dict()

        mrz: Union[None, Unset, dict[str, Any]]
        if isinstance(self.mrz, Unset):
            mrz = UNSET
        elif isinstance(self.mrz, DocumentVerificationResultMrzType0):
            mrz = self.mrz.to_dict()
        else:
            mrz = self.mrz

        fraud: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.fraud, Unset):
            fraud = self.fraud.to_dict()

        authenticity: Union[None, Unset, dict[str, Any]]
        if isinstance(self.authenticity, Unset):
            authenticity = UNSET
        elif isinstance(self.authenticity, DocumentVerificationResultAuthenticityType0):
            authenticity = self.authenticity.to_dict()
        else:
            authenticity = self.authenticity

        checks_not_run: Union[Unset, list[str]] = UNSET
        if not isinstance(self.checks_not_run, Unset):
            checks_not_run = self.checks_not_run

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
        if outcome is not UNSET:
            field_dict["outcome"] = outcome
        if reason is not UNSET:
            field_dict["reason"] = reason
        if document is not UNSET:
            field_dict["document"] = document
        if fields is not UNSET:
            field_dict["fields"] = fields
        if mrz is not UNSET:
            field_dict["mrz"] = mrz
        if fraud is not UNSET:
            field_dict["fraud"] = fraud
        if authenticity is not UNSET:
            field_dict["authenticity"] = authenticity
        if checks_not_run is not UNSET:
            field_dict["checks_not_run"] = checks_not_run

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.document_verification_result_fields import (
            DocumentVerificationResultFields,
        )
        from ..models.document_verification_result_mrz_type_0 import (
            DocumentVerificationResultMrzType0,
        )
        from ..models.document_verification_result_document import (
            DocumentVerificationResultDocument,
        )
        from ..models.document_verification_result_authenticity_type_0 import (
            DocumentVerificationResultAuthenticityType0,
        )
        from ..models.document_verification_result_fraud import (
            DocumentVerificationResultFraud,
        )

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
        decision: Union[Unset, DocumentVerificationResultDecision]
        if isinstance(_decision, Unset):
            decision = UNSET
        else:
            decision = DocumentVerificationResultDecision(_decision)

        def _parse_outcome(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        outcome = _parse_outcome(d.pop("outcome", UNSET))

        def _parse_reason(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        reason = _parse_reason(d.pop("reason", UNSET))

        _document = d.pop("document", UNSET)
        document: Union[Unset, DocumentVerificationResultDocument]
        if isinstance(_document, Unset):
            document = UNSET
        else:
            document = DocumentVerificationResultDocument.from_dict(_document)

        _fields = d.pop("fields", UNSET)
        fields: Union[Unset, DocumentVerificationResultFields]
        if isinstance(_fields, Unset):
            fields = UNSET
        else:
            fields = DocumentVerificationResultFields.from_dict(_fields)

        def _parse_mrz(
            data: object,
        ) -> Union["DocumentVerificationResultMrzType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                mrz_type_0 = DocumentVerificationResultMrzType0.from_dict(data)

                return mrz_type_0
            except:  # noqa: E722
                pass
            return cast(Union["DocumentVerificationResultMrzType0", None, Unset], data)

        mrz = _parse_mrz(d.pop("mrz", UNSET))

        _fraud = d.pop("fraud", UNSET)
        fraud: Union[Unset, DocumentVerificationResultFraud]
        if isinstance(_fraud, Unset):
            fraud = UNSET
        else:
            fraud = DocumentVerificationResultFraud.from_dict(_fraud)

        def _parse_authenticity(
            data: object,
        ) -> Union["DocumentVerificationResultAuthenticityType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                authenticity_type_0 = (
                    DocumentVerificationResultAuthenticityType0.from_dict(data)
                )

                return authenticity_type_0
            except:  # noqa: E722
                pass
            return cast(
                Union["DocumentVerificationResultAuthenticityType0", None, Unset], data
            )

        authenticity = _parse_authenticity(d.pop("authenticity", UNSET))

        checks_not_run = cast(list[str], d.pop("checks_not_run", UNSET))

        document_verification_result = cls(
            check_id=check_id,
            product=product,
            environment=environment,
            sandbox=sandbox,
            checked_at=checked_at,
            reference_id=reference_id,
            signed_result=signed_result,
            decision=decision,
            outcome=outcome,
            reason=reason,
            document=document,
            fields=fields,
            mrz=mrz,
            fraud=fraud,
            authenticity=authenticity,
            checks_not_run=checks_not_run,
        )

        document_verification_result.additional_properties = d
        return document_verification_result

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
