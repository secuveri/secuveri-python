from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.document_verification_status import DocumentVerificationStatus
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import cast, Union
from typing import Union
from uuid import UUID
import datetime

if TYPE_CHECKING:
    from ..models.document_verification_error import DocumentVerificationError
    from ..models.document_verification_result import DocumentVerificationResult


T = TypeVar("T", bound="DocumentVerification")


@_attrs_define
class DocumentVerification:
    """
    Attributes:
        check_id (UUID):
        status (DocumentVerificationStatus):
        product (Union[Unset, str]):
        environment (Union[None, Unset, str]):
        sandbox (Union[Unset, bool]):
        created_at (Union[Unset, datetime.datetime]):
        completed_at (Union[None, Unset, datetime.datetime]):
        reference_id (Union[Unset, str]):
        poll_url (Union[Unset, str]):
        result (Union[Unset, DocumentVerificationResult]):
        error (Union[Unset, DocumentVerificationError]):
    """

    check_id: UUID
    status: DocumentVerificationStatus
    product: Union[Unset, str] = UNSET
    environment: Union[None, Unset, str] = UNSET
    sandbox: Union[Unset, bool] = UNSET
    created_at: Union[Unset, datetime.datetime] = UNSET
    completed_at: Union[None, Unset, datetime.datetime] = UNSET
    reference_id: Union[Unset, str] = UNSET
    poll_url: Union[Unset, str] = UNSET
    result: Union[Unset, "DocumentVerificationResult"] = UNSET
    error: Union[Unset, "DocumentVerificationError"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.document_verification_error import DocumentVerificationError
        from ..models.document_verification_result import DocumentVerificationResult

        check_id = str(self.check_id)

        status = self.status.value

        product = self.product

        environment: Union[None, Unset, str]
        if isinstance(self.environment, Unset):
            environment = UNSET
        else:
            environment = self.environment

        sandbox = self.sandbox

        created_at: Union[Unset, str] = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        completed_at: Union[None, Unset, str]
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        reference_id = self.reference_id

        poll_url = self.poll_url

        result: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        error: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.error, Unset):
            error = self.error.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "check_id": check_id,
                "status": status,
            }
        )
        if product is not UNSET:
            field_dict["product"] = product
        if environment is not UNSET:
            field_dict["environment"] = environment
        if sandbox is not UNSET:
            field_dict["sandbox"] = sandbox
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at
        if reference_id is not UNSET:
            field_dict["reference_id"] = reference_id
        if poll_url is not UNSET:
            field_dict["poll_url"] = poll_url
        if result is not UNSET:
            field_dict["result"] = result
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.document_verification_error import DocumentVerificationError
        from ..models.document_verification_result import DocumentVerificationResult

        d = dict(src_dict)
        check_id = UUID(d.pop("check_id"))

        status = DocumentVerificationStatus(d.pop("status"))

        product = d.pop("product", UNSET)

        def _parse_environment(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        environment = _parse_environment(d.pop("environment", UNSET))

        sandbox = d.pop("sandbox", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: Union[Unset, datetime.datetime]
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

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

        reference_id = d.pop("reference_id", UNSET)

        poll_url = d.pop("poll_url", UNSET)

        _result = d.pop("result", UNSET)
        result: Union[Unset, DocumentVerificationResult]
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = DocumentVerificationResult.from_dict(_result)

        _error = d.pop("error", UNSET)
        error: Union[Unset, DocumentVerificationError]
        if isinstance(_error, Unset):
            error = UNSET
        else:
            error = DocumentVerificationError.from_dict(_error)

        document_verification = cls(
            check_id=check_id,
            status=status,
            product=product,
            environment=environment,
            sandbox=sandbox,
            created_at=created_at,
            completed_at=completed_at,
            reference_id=reference_id,
            poll_url=poll_url,
            result=result,
            error=error,
        )

        document_verification.additional_properties = d
        return document_verification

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
