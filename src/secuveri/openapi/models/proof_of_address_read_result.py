from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.proof_of_address_read_result_state import ProofOfAddressReadResultState
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import cast, Union
from typing import Union
from uuid import UUID
import datetime

if TYPE_CHECKING:
    from ..models.proof_of_address_read_result_qr_bill_type_0 import (
        ProofOfAddressReadResultQrBillType0,
    )
    from ..models.proof_of_address_read_result_pdf_type_0 import (
        ProofOfAddressReadResultPdfType0,
    )
    from ..models.proof_of_address_read_result_address_type_0 import (
        ProofOfAddressReadResultAddressType0,
    )


T = TypeVar("T", bound="ProofOfAddressReadResult")


@_attrs_define
class ProofOfAddressReadResult:
    """
    Attributes:
        check_id (Union[Unset, UUID]):
        product (Union[Unset, str]):
        environment (Union[None, Unset, str]):
        sandbox (Union[Unset, bool]):
        checked_at (Union[Unset, datetime.datetime]):
        reference_id (Union[Unset, str]):
        signed_result (Union[Unset, str]): The same answer as an ES256 JWS, verifiable with /.well-known/jwks.json.
        state (Union[Unset, ProofOfAddressReadResultState]):
        read (Union[Unset, bool]): Whether the reader read the file (what is charged).
        consistent (Union[Unset, bool]):
        findings (Union[Unset, list[str]]):
        document_type (Union[None, Unset, str]):
        issuer (Union[None, Unset, str]):
        issued_on (Union[None, Unset, str]):
        age_days (Union[None, Unset, int]):
        name_score (Union[None, Unset, float]):
        address (Union['ProofOfAddressReadResultAddressType0', None, Unset]):
        postcode_match (Union[None, Unset, bool]):
        qr_bill (Union['ProofOfAddressReadResultQrBillType0', None, Unset]):
        pdf (Union['ProofOfAddressReadResultPdfType0', None, Unset]):
    """

    check_id: Union[Unset, UUID] = UNSET
    product: Union[Unset, str] = UNSET
    environment: Union[None, Unset, str] = UNSET
    sandbox: Union[Unset, bool] = UNSET
    checked_at: Union[Unset, datetime.datetime] = UNSET
    reference_id: Union[Unset, str] = UNSET
    signed_result: Union[Unset, str] = UNSET
    state: Union[Unset, ProofOfAddressReadResultState] = UNSET
    read: Union[Unset, bool] = UNSET
    consistent: Union[Unset, bool] = UNSET
    findings: Union[Unset, list[str]] = UNSET
    document_type: Union[None, Unset, str] = UNSET
    issuer: Union[None, Unset, str] = UNSET
    issued_on: Union[None, Unset, str] = UNSET
    age_days: Union[None, Unset, int] = UNSET
    name_score: Union[None, Unset, float] = UNSET
    address: Union["ProofOfAddressReadResultAddressType0", None, Unset] = UNSET
    postcode_match: Union[None, Unset, bool] = UNSET
    qr_bill: Union["ProofOfAddressReadResultQrBillType0", None, Unset] = UNSET
    pdf: Union["ProofOfAddressReadResultPdfType0", None, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.proof_of_address_read_result_qr_bill_type_0 import (
            ProofOfAddressReadResultQrBillType0,
        )
        from ..models.proof_of_address_read_result_pdf_type_0 import (
            ProofOfAddressReadResultPdfType0,
        )
        from ..models.proof_of_address_read_result_address_type_0 import (
            ProofOfAddressReadResultAddressType0,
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

        state: Union[Unset, str] = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        read = self.read

        consistent = self.consistent

        findings: Union[Unset, list[str]] = UNSET
        if not isinstance(self.findings, Unset):
            findings = self.findings

        document_type: Union[None, Unset, str]
        if isinstance(self.document_type, Unset):
            document_type = UNSET
        else:
            document_type = self.document_type

        issuer: Union[None, Unset, str]
        if isinstance(self.issuer, Unset):
            issuer = UNSET
        else:
            issuer = self.issuer

        issued_on: Union[None, Unset, str]
        if isinstance(self.issued_on, Unset):
            issued_on = UNSET
        else:
            issued_on = self.issued_on

        age_days: Union[None, Unset, int]
        if isinstance(self.age_days, Unset):
            age_days = UNSET
        else:
            age_days = self.age_days

        name_score: Union[None, Unset, float]
        if isinstance(self.name_score, Unset):
            name_score = UNSET
        else:
            name_score = self.name_score

        address: Union[None, Unset, dict[str, Any]]
        if isinstance(self.address, Unset):
            address = UNSET
        elif isinstance(self.address, ProofOfAddressReadResultAddressType0):
            address = self.address.to_dict()
        else:
            address = self.address

        postcode_match: Union[None, Unset, bool]
        if isinstance(self.postcode_match, Unset):
            postcode_match = UNSET
        else:
            postcode_match = self.postcode_match

        qr_bill: Union[None, Unset, dict[str, Any]]
        if isinstance(self.qr_bill, Unset):
            qr_bill = UNSET
        elif isinstance(self.qr_bill, ProofOfAddressReadResultQrBillType0):
            qr_bill = self.qr_bill.to_dict()
        else:
            qr_bill = self.qr_bill

        pdf: Union[None, Unset, dict[str, Any]]
        if isinstance(self.pdf, Unset):
            pdf = UNSET
        elif isinstance(self.pdf, ProofOfAddressReadResultPdfType0):
            pdf = self.pdf.to_dict()
        else:
            pdf = self.pdf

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
        if state is not UNSET:
            field_dict["state"] = state
        if read is not UNSET:
            field_dict["read"] = read
        if consistent is not UNSET:
            field_dict["consistent"] = consistent
        if findings is not UNSET:
            field_dict["findings"] = findings
        if document_type is not UNSET:
            field_dict["document_type"] = document_type
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if issued_on is not UNSET:
            field_dict["issued_on"] = issued_on
        if age_days is not UNSET:
            field_dict["age_days"] = age_days
        if name_score is not UNSET:
            field_dict["name_score"] = name_score
        if address is not UNSET:
            field_dict["address"] = address
        if postcode_match is not UNSET:
            field_dict["postcode_match"] = postcode_match
        if qr_bill is not UNSET:
            field_dict["qr_bill"] = qr_bill
        if pdf is not UNSET:
            field_dict["pdf"] = pdf

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.proof_of_address_read_result_qr_bill_type_0 import (
            ProofOfAddressReadResultQrBillType0,
        )
        from ..models.proof_of_address_read_result_pdf_type_0 import (
            ProofOfAddressReadResultPdfType0,
        )
        from ..models.proof_of_address_read_result_address_type_0 import (
            ProofOfAddressReadResultAddressType0,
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

        _state = d.pop("state", UNSET)
        state: Union[Unset, ProofOfAddressReadResultState]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = ProofOfAddressReadResultState(_state)

        read = d.pop("read", UNSET)

        consistent = d.pop("consistent", UNSET)

        findings = cast(list[str], d.pop("findings", UNSET))

        def _parse_document_type(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        document_type = _parse_document_type(d.pop("document_type", UNSET))

        def _parse_issuer(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        issuer = _parse_issuer(d.pop("issuer", UNSET))

        def _parse_issued_on(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        issued_on = _parse_issued_on(d.pop("issued_on", UNSET))

        def _parse_age_days(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        age_days = _parse_age_days(d.pop("age_days", UNSET))

        def _parse_name_score(data: object) -> Union[None, Unset, float]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, float], data)

        name_score = _parse_name_score(d.pop("name_score", UNSET))

        def _parse_address(
            data: object,
        ) -> Union["ProofOfAddressReadResultAddressType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                address_type_0 = ProofOfAddressReadResultAddressType0.from_dict(data)

                return address_type_0
            except:  # noqa: E722
                pass
            return cast(
                Union["ProofOfAddressReadResultAddressType0", None, Unset], data
            )

        address = _parse_address(d.pop("address", UNSET))

        def _parse_postcode_match(data: object) -> Union[None, Unset, bool]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, bool], data)

        postcode_match = _parse_postcode_match(d.pop("postcode_match", UNSET))

        def _parse_qr_bill(
            data: object,
        ) -> Union["ProofOfAddressReadResultQrBillType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                qr_bill_type_0 = ProofOfAddressReadResultQrBillType0.from_dict(data)

                return qr_bill_type_0
            except:  # noqa: E722
                pass
            return cast(Union["ProofOfAddressReadResultQrBillType0", None, Unset], data)

        qr_bill = _parse_qr_bill(d.pop("qr_bill", UNSET))

        def _parse_pdf(
            data: object,
        ) -> Union["ProofOfAddressReadResultPdfType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pdf_type_0 = ProofOfAddressReadResultPdfType0.from_dict(data)

                return pdf_type_0
            except:  # noqa: E722
                pass
            return cast(Union["ProofOfAddressReadResultPdfType0", None, Unset], data)

        pdf = _parse_pdf(d.pop("pdf", UNSET))

        proof_of_address_read_result = cls(
            check_id=check_id,
            product=product,
            environment=environment,
            sandbox=sandbox,
            checked_at=checked_at,
            reference_id=reference_id,
            signed_result=signed_result,
            state=state,
            read=read,
            consistent=consistent,
            findings=findings,
            document_type=document_type,
            issuer=issuer,
            issued_on=issued_on,
            age_days=age_days,
            name_score=name_score,
            address=address,
            postcode_match=postcode_match,
            qr_bill=qr_bill,
            pdf=pdf,
        )

        proof_of_address_read_result.additional_properties = d
        return proof_of_address_read_result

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
