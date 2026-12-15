from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.finma_record_kind import FinmaRecordKind
from ..models.finma_record_record_version import FinmaRecordRecordVersion
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import cast, Union
from typing import Union
import datetime

if TYPE_CHECKING:
    from ..models.finma_record_security_feature_selection_type_0 import (
        FinmaRecordSecurityFeatureSelectionType0,
    )
    from ..models.finma_record_requirements_item import FinmaRecordRequirementsItem
    from ..models.finma_record_reviewer_actions_item import (
        FinmaRecordReviewerActionsItem,
    )
    from ..models.finma_record_identification_equivalence import (
        FinmaRecordIdentificationEquivalence,
    )


T = TypeVar("T", bound="FinmaRecord")


@_attrs_define
class FinmaRecord:
    """The FINMA Circular 2016/7 identification record of one verification. Outcomes: MET, NOT_MET, REVIEW, NOT_APPLICABLE,
    NOT_SUPPORTED, INFORMATION.

        Attributes:
            record_version (Union[Unset, FinmaRecordRecordVersion]):
            kind (Union[Unset, FinmaRecordKind]):
            generated_at (Union[Unset, datetime.datetime]):
            verification_id (Union[None, Unset, str]):
            status (Union[None, Unset, str]):
            requirements (Union[Unset, list['FinmaRecordRequirementsItem']]):
            security_feature_selection (Union['FinmaRecordSecurityFeatureSelectionType0', None, Unset]):
            reviewer_actions (Union[Unset, list['FinmaRecordReviewerActionsItem']]):
            identification_equivalence (Union[Unset, FinmaRecordIdentificationEquivalence]): in_person only when the
                verification was approved with every requirement met. Otherwise simple_copy: not equivalent to identification in
                person (Rz 28/30). pending while there is no final decision.
            limitations (Union[Unset, list[str]]):
    """

    record_version: Union[Unset, FinmaRecordRecordVersion] = UNSET
    kind: Union[Unset, FinmaRecordKind] = UNSET
    generated_at: Union[Unset, datetime.datetime] = UNSET
    verification_id: Union[None, Unset, str] = UNSET
    status: Union[None, Unset, str] = UNSET
    requirements: Union[Unset, list["FinmaRecordRequirementsItem"]] = UNSET
    security_feature_selection: Union[
        "FinmaRecordSecurityFeatureSelectionType0", None, Unset
    ] = UNSET
    reviewer_actions: Union[Unset, list["FinmaRecordReviewerActionsItem"]] = UNSET
    identification_equivalence: Union[Unset, "FinmaRecordIdentificationEquivalence"] = (
        UNSET
    )
    limitations: Union[Unset, list[str]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.finma_record_security_feature_selection_type_0 import (
            FinmaRecordSecurityFeatureSelectionType0,
        )
        from ..models.finma_record_requirements_item import FinmaRecordRequirementsItem
        from ..models.finma_record_reviewer_actions_item import (
            FinmaRecordReviewerActionsItem,
        )
        from ..models.finma_record_identification_equivalence import (
            FinmaRecordIdentificationEquivalence,
        )

        record_version: Union[Unset, int] = UNSET
        if not isinstance(self.record_version, Unset):
            record_version = self.record_version.value

        kind: Union[Unset, str] = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        generated_at: Union[Unset, str] = UNSET
        if not isinstance(self.generated_at, Unset):
            generated_at = self.generated_at.isoformat()

        verification_id: Union[None, Unset, str]
        if isinstance(self.verification_id, Unset):
            verification_id = UNSET
        else:
            verification_id = self.verification_id

        status: Union[None, Unset, str]
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        requirements: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.requirements, Unset):
            requirements = []
            for requirements_item_data in self.requirements:
                requirements_item = requirements_item_data.to_dict()
                requirements.append(requirements_item)

        security_feature_selection: Union[None, Unset, dict[str, Any]]
        if isinstance(self.security_feature_selection, Unset):
            security_feature_selection = UNSET
        elif isinstance(
            self.security_feature_selection, FinmaRecordSecurityFeatureSelectionType0
        ):
            security_feature_selection = self.security_feature_selection.to_dict()
        else:
            security_feature_selection = self.security_feature_selection

        reviewer_actions: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.reviewer_actions, Unset):
            reviewer_actions = []
            for reviewer_actions_item_data in self.reviewer_actions:
                reviewer_actions_item = reviewer_actions_item_data.to_dict()
                reviewer_actions.append(reviewer_actions_item)

        identification_equivalence: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.identification_equivalence, Unset):
            identification_equivalence = self.identification_equivalence.to_dict()

        limitations: Union[Unset, list[str]] = UNSET
        if not isinstance(self.limitations, Unset):
            limitations = self.limitations

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if record_version is not UNSET:
            field_dict["record_version"] = record_version
        if kind is not UNSET:
            field_dict["kind"] = kind
        if generated_at is not UNSET:
            field_dict["generated_at"] = generated_at
        if verification_id is not UNSET:
            field_dict["verification_id"] = verification_id
        if status is not UNSET:
            field_dict["status"] = status
        if requirements is not UNSET:
            field_dict["requirements"] = requirements
        if security_feature_selection is not UNSET:
            field_dict["security_feature_selection"] = security_feature_selection
        if reviewer_actions is not UNSET:
            field_dict["reviewer_actions"] = reviewer_actions
        if identification_equivalence is not UNSET:
            field_dict["identification_equivalence"] = identification_equivalence
        if limitations is not UNSET:
            field_dict["limitations"] = limitations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.finma_record_security_feature_selection_type_0 import (
            FinmaRecordSecurityFeatureSelectionType0,
        )
        from ..models.finma_record_requirements_item import FinmaRecordRequirementsItem
        from ..models.finma_record_reviewer_actions_item import (
            FinmaRecordReviewerActionsItem,
        )
        from ..models.finma_record_identification_equivalence import (
            FinmaRecordIdentificationEquivalence,
        )

        d = dict(src_dict)
        _record_version = d.pop("record_version", UNSET)
        record_version: Union[Unset, FinmaRecordRecordVersion]
        if isinstance(_record_version, Unset):
            record_version = UNSET
        else:
            record_version = FinmaRecordRecordVersion(_record_version)

        _kind = d.pop("kind", UNSET)
        kind: Union[Unset, FinmaRecordKind]
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = FinmaRecordKind(_kind)

        _generated_at = d.pop("generated_at", UNSET)
        generated_at: Union[Unset, datetime.datetime]
        if isinstance(_generated_at, Unset):
            generated_at = UNSET
        else:
            generated_at = isoparse(_generated_at)

        def _parse_verification_id(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        verification_id = _parse_verification_id(d.pop("verification_id", UNSET))

        def _parse_status(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        status = _parse_status(d.pop("status", UNSET))

        requirements = []
        _requirements = d.pop("requirements", UNSET)
        for requirements_item_data in _requirements or []:
            requirements_item = FinmaRecordRequirementsItem.from_dict(
                requirements_item_data
            )

            requirements.append(requirements_item)

        def _parse_security_feature_selection(
            data: object,
        ) -> Union["FinmaRecordSecurityFeatureSelectionType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                security_feature_selection_type_0 = (
                    FinmaRecordSecurityFeatureSelectionType0.from_dict(data)
                )

                return security_feature_selection_type_0
            except:  # noqa: E722
                pass
            return cast(
                Union["FinmaRecordSecurityFeatureSelectionType0", None, Unset], data
            )

        security_feature_selection = _parse_security_feature_selection(
            d.pop("security_feature_selection", UNSET)
        )

        reviewer_actions = []
        _reviewer_actions = d.pop("reviewer_actions", UNSET)
        for reviewer_actions_item_data in _reviewer_actions or []:
            reviewer_actions_item = FinmaRecordReviewerActionsItem.from_dict(
                reviewer_actions_item_data
            )

            reviewer_actions.append(reviewer_actions_item)

        _identification_equivalence = d.pop("identification_equivalence", UNSET)
        identification_equivalence: Union[Unset, FinmaRecordIdentificationEquivalence]
        if isinstance(_identification_equivalence, Unset):
            identification_equivalence = UNSET
        else:
            identification_equivalence = FinmaRecordIdentificationEquivalence.from_dict(
                _identification_equivalence
            )

        limitations = cast(list[str], d.pop("limitations", UNSET))

        finma_record = cls(
            record_version=record_version,
            kind=kind,
            generated_at=generated_at,
            verification_id=verification_id,
            status=status,
            requirements=requirements,
            security_feature_selection=security_feature_selection,
            reviewer_actions=reviewer_actions,
            identification_equivalence=identification_equivalence,
            limitations=limitations,
        )

        finma_record.additional_properties = d
        return finma_record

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
