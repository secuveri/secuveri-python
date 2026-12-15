from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import cast, Union
from typing import Union
from uuid import UUID
import datetime

if TYPE_CHECKING:
    from ..models.verification_summary_metadata_type_0 import (
        VerificationSummaryMetadataType0,
    )


T = TypeVar("T", bound="VerificationSummary")


@_attrs_define
class VerificationSummary:
    """
    Attributes:
        verification_id (Union[Unset, str]):
        session_id (Union[Unset, UUID]):
        workflow_id (Union[None, Unset, str]):
        vendor_data (Union[None, Unset, str]):
        metadata (Union['VerificationSummaryMetadataType0', None, Unset]):
        status (Union[Unset, str]):
        verdict (Union[None, Unset, str]):
        outcome_reason (Union[None, Unset, str]):
        environment (Union[None, Unset, str]):
        sandbox (Union[Unset, bool]):
        created_at (Union[None, Unset, datetime.datetime]):
        completed_at (Union[None, Unset, datetime.datetime]):
    """

    verification_id: Union[Unset, str] = UNSET
    session_id: Union[Unset, UUID] = UNSET
    workflow_id: Union[None, Unset, str] = UNSET
    vendor_data: Union[None, Unset, str] = UNSET
    metadata: Union["VerificationSummaryMetadataType0", None, Unset] = UNSET
    status: Union[Unset, str] = UNSET
    verdict: Union[None, Unset, str] = UNSET
    outcome_reason: Union[None, Unset, str] = UNSET
    environment: Union[None, Unset, str] = UNSET
    sandbox: Union[Unset, bool] = UNSET
    created_at: Union[None, Unset, datetime.datetime] = UNSET
    completed_at: Union[None, Unset, datetime.datetime] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.verification_summary_metadata_type_0 import (
            VerificationSummaryMetadataType0,
        )

        verification_id = self.verification_id

        session_id: Union[Unset, str] = UNSET
        if not isinstance(self.session_id, Unset):
            session_id = str(self.session_id)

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
        elif isinstance(self.metadata, VerificationSummaryMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        status = self.status

        verdict: Union[None, Unset, str]
        if isinstance(self.verdict, Unset):
            verdict = UNSET
        else:
            verdict = self.verdict

        outcome_reason: Union[None, Unset, str]
        if isinstance(self.outcome_reason, Unset):
            outcome_reason = UNSET
        else:
            outcome_reason = self.outcome_reason

        environment: Union[None, Unset, str]
        if isinstance(self.environment, Unset):
            environment = UNSET
        else:
            environment = self.environment

        sandbox = self.sandbox

        created_at: Union[None, Unset, str]
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        completed_at: Union[None, Unset, str]
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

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
        if outcome_reason is not UNSET:
            field_dict["outcome_reason"] = outcome_reason
        if environment is not UNSET:
            field_dict["environment"] = environment
        if sandbox is not UNSET:
            field_dict["sandbox"] = sandbox
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.verification_summary_metadata_type_0 import (
            VerificationSummaryMetadataType0,
        )

        d = dict(src_dict)
        verification_id = d.pop("verification_id", UNSET)

        _session_id = d.pop("session_id", UNSET)
        session_id: Union[Unset, UUID]
        if isinstance(_session_id, Unset):
            session_id = UNSET
        else:
            session_id = UUID(_session_id)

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
        ) -> Union["VerificationSummaryMetadataType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = VerificationSummaryMetadataType0.from_dict(data)

                return metadata_type_0
            except:  # noqa: E722
                pass
            return cast(Union["VerificationSummaryMetadataType0", None, Unset], data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        status = d.pop("status", UNSET)

        def _parse_verdict(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        verdict = _parse_verdict(d.pop("verdict", UNSET))

        def _parse_outcome_reason(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        outcome_reason = _parse_outcome_reason(d.pop("outcome_reason", UNSET))

        def _parse_environment(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        environment = _parse_environment(d.pop("environment", UNSET))

        sandbox = d.pop("sandbox", UNSET)

        def _parse_created_at(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = isoparse(data)

                return created_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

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

        verification_summary = cls(
            verification_id=verification_id,
            session_id=session_id,
            workflow_id=workflow_id,
            vendor_data=vendor_data,
            metadata=metadata,
            status=status,
            verdict=verdict,
            outcome_reason=outcome_reason,
            environment=environment,
            sandbox=sandbox,
            created_at=created_at,
            completed_at=completed_at,
        )

        verification_summary.additional_properties = d
        return verification_summary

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
