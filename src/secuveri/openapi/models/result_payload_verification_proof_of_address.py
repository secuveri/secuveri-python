from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.result_payload_verification_proof_of_address_document_type_type_1 import (
    ResultPayloadVerificationProofOfAddressDocumentTypeType1,
)
from ..models.result_payload_verification_proof_of_address_document_type_type_2_type_1 import (
    ResultPayloadVerificationProofOfAddressDocumentTypeType2Type1,
)
from ..models.result_payload_verification_proof_of_address_document_type_type_3_type_1 import (
    ResultPayloadVerificationProofOfAddressDocumentTypeType3Type1,
)
from ..models.result_payload_verification_proof_of_address_max_age_days_type_1 import (
    ResultPayloadVerificationProofOfAddressMaxAgeDaysType1,
)
from ..models.result_payload_verification_proof_of_address_max_age_days_type_2_type_1 import (
    ResultPayloadVerificationProofOfAddressMaxAgeDaysType2Type1,
)
from ..models.result_payload_verification_proof_of_address_max_age_days_type_3_type_1 import (
    ResultPayloadVerificationProofOfAddressMaxAgeDaysType3Type1,
)
from ..models.result_payload_verification_proof_of_address_state_type_1 import (
    ResultPayloadVerificationProofOfAddressStateType1,
)
from ..models.result_payload_verification_proof_of_address_state_type_2_type_1 import (
    ResultPayloadVerificationProofOfAddressStateType2Type1,
)
from ..models.result_payload_verification_proof_of_address_state_type_3_type_1 import (
    ResultPayloadVerificationProofOfAddressStateType3Type1,
)
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import cast, Union
from typing import Union
import datetime


T = TypeVar("T", bound="ResultPayloadVerificationProofOfAddress")


@_attrs_define
class ResultPayloadVerificationProofOfAddress:
    """Present when the workflow asks for a proof of address: what the reader concluded, without the name, address or
    issuer it read (those are in the dashboard). The reader never approves a document on its own.

        Attributes:
            state (Union[None, ResultPayloadVerificationProofOfAddressStateType1,
                ResultPayloadVerificationProofOfAddressStateType2Type1, ResultPayloadVerificationProofOfAddressStateType3Type1,
                Unset]): PASS: read and consistent. REVIEW: read, with findings. ERROR: could not be read (a review, never a
                decline). PROCESSING: the reader did not answer in time.
            consistent (Union[Unset, bool]): The name matches the ID, the date is recent, issuer and address were read, no
                edit signs.
            findings (Union[Unset, list[str]]): Reader findings, e.g. DOCUMENT_TOO_OLD, DATE_IN_FUTURE, NO_NAME_OR_ADDRESS,
                NOT_PROOF_OF_ADDRESS, EDIT_EVIDENCE (these decline by default), NAME_MISMATCH, NAME_NOT_FOUND, DATE_NOT_FOUND,
                ISSUER_UNKNOWN, ADDRESS_NOT_FOUND, ADDRESS_COUNTRY_DIFFERS, LOW_TEXT_QUALITY, ENCRYPTED_PDF, READ_TIMEOUT.
            document_type (Union[None, ResultPayloadVerificationProofOfAddressDocumentTypeType1,
                ResultPayloadVerificationProofOfAddressDocumentTypeType2Type1,
                ResultPayloadVerificationProofOfAddressDocumentTypeType3Type1, Unset]):
            issued_on (Union[None, Unset, datetime.date]):
            age_days (Union[None, Unset, int]):
            max_age_days (Union[None, ResultPayloadVerificationProofOfAddressMaxAgeDaysType1,
                ResultPayloadVerificationProofOfAddressMaxAgeDaysType2Type1,
                ResultPayloadVerificationProofOfAddressMaxAgeDaysType3Type1, Unset]):
            name_score (Union[None, Unset, float]): Match of the name on the document with the ID, 0 to 1.
            address_country (Union[None, Unset, str]): ISO 3166-1 alpha-2 country of the address.
    """

    state: Union[
        None,
        ResultPayloadVerificationProofOfAddressStateType1,
        ResultPayloadVerificationProofOfAddressStateType2Type1,
        ResultPayloadVerificationProofOfAddressStateType3Type1,
        Unset,
    ] = UNSET
    consistent: Union[Unset, bool] = UNSET
    findings: Union[Unset, list[str]] = UNSET
    document_type: Union[
        None,
        ResultPayloadVerificationProofOfAddressDocumentTypeType1,
        ResultPayloadVerificationProofOfAddressDocumentTypeType2Type1,
        ResultPayloadVerificationProofOfAddressDocumentTypeType3Type1,
        Unset,
    ] = UNSET
    issued_on: Union[None, Unset, datetime.date] = UNSET
    age_days: Union[None, Unset, int] = UNSET
    max_age_days: Union[
        None,
        ResultPayloadVerificationProofOfAddressMaxAgeDaysType1,
        ResultPayloadVerificationProofOfAddressMaxAgeDaysType2Type1,
        ResultPayloadVerificationProofOfAddressMaxAgeDaysType3Type1,
        Unset,
    ] = UNSET
    name_score: Union[None, Unset, float] = UNSET
    address_country: Union[None, Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        state: Union[None, Unset, str]
        if isinstance(self.state, Unset):
            state = UNSET
        elif isinstance(self.state, ResultPayloadVerificationProofOfAddressStateType1):
            state = self.state.value
        elif isinstance(
            self.state, ResultPayloadVerificationProofOfAddressStateType2Type1
        ):
            state = self.state.value
        elif isinstance(
            self.state, ResultPayloadVerificationProofOfAddressStateType3Type1
        ):
            state = self.state.value
        else:
            state = self.state

        consistent = self.consistent

        findings: Union[Unset, list[str]] = UNSET
        if not isinstance(self.findings, Unset):
            findings = self.findings

        document_type: Union[None, Unset, str]
        if isinstance(self.document_type, Unset):
            document_type = UNSET
        elif isinstance(
            self.document_type, ResultPayloadVerificationProofOfAddressDocumentTypeType1
        ):
            document_type = self.document_type.value
        elif isinstance(
            self.document_type,
            ResultPayloadVerificationProofOfAddressDocumentTypeType2Type1,
        ):
            document_type = self.document_type.value
        elif isinstance(
            self.document_type,
            ResultPayloadVerificationProofOfAddressDocumentTypeType3Type1,
        ):
            document_type = self.document_type.value
        else:
            document_type = self.document_type

        issued_on: Union[None, Unset, str]
        if isinstance(self.issued_on, Unset):
            issued_on = UNSET
        elif isinstance(self.issued_on, datetime.date):
            issued_on = self.issued_on.isoformat()
        else:
            issued_on = self.issued_on

        age_days: Union[None, Unset, int]
        if isinstance(self.age_days, Unset):
            age_days = UNSET
        else:
            age_days = self.age_days

        max_age_days: Union[None, Unset, int]
        if isinstance(self.max_age_days, Unset):
            max_age_days = UNSET
        elif isinstance(
            self.max_age_days, ResultPayloadVerificationProofOfAddressMaxAgeDaysType1
        ):
            max_age_days = self.max_age_days.value
        elif isinstance(
            self.max_age_days,
            ResultPayloadVerificationProofOfAddressMaxAgeDaysType2Type1,
        ):
            max_age_days = self.max_age_days.value
        elif isinstance(
            self.max_age_days,
            ResultPayloadVerificationProofOfAddressMaxAgeDaysType3Type1,
        ):
            max_age_days = self.max_age_days.value
        else:
            max_age_days = self.max_age_days

        name_score: Union[None, Unset, float]
        if isinstance(self.name_score, Unset):
            name_score = UNSET
        else:
            name_score = self.name_score

        address_country: Union[None, Unset, str]
        if isinstance(self.address_country, Unset):
            address_country = UNSET
        else:
            address_country = self.address_country

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if state is not UNSET:
            field_dict["state"] = state
        if consistent is not UNSET:
            field_dict["consistent"] = consistent
        if findings is not UNSET:
            field_dict["findings"] = findings
        if document_type is not UNSET:
            field_dict["document_type"] = document_type
        if issued_on is not UNSET:
            field_dict["issued_on"] = issued_on
        if age_days is not UNSET:
            field_dict["age_days"] = age_days
        if max_age_days is not UNSET:
            field_dict["max_age_days"] = max_age_days
        if name_score is not UNSET:
            field_dict["name_score"] = name_score
        if address_country is not UNSET:
            field_dict["address_country"] = address_country

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_state(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationProofOfAddressStateType1,
            ResultPayloadVerificationProofOfAddressStateType2Type1,
            ResultPayloadVerificationProofOfAddressStateType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_1 = ResultPayloadVerificationProofOfAddressStateType1(data)

                return state_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_2_type_1 = (
                    ResultPayloadVerificationProofOfAddressStateType2Type1(data)
                )

                return state_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_3_type_1 = (
                    ResultPayloadVerificationProofOfAddressStateType3Type1(data)
                )

                return state_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationProofOfAddressStateType1,
                    ResultPayloadVerificationProofOfAddressStateType2Type1,
                    ResultPayloadVerificationProofOfAddressStateType3Type1,
                    Unset,
                ],
                data,
            )

        state = _parse_state(d.pop("state", UNSET))

        consistent = d.pop("consistent", UNSET)

        findings = cast(list[str], d.pop("findings", UNSET))

        def _parse_document_type(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationProofOfAddressDocumentTypeType1,
            ResultPayloadVerificationProofOfAddressDocumentTypeType2Type1,
            ResultPayloadVerificationProofOfAddressDocumentTypeType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                document_type_type_1 = (
                    ResultPayloadVerificationProofOfAddressDocumentTypeType1(data)
                )

                return document_type_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                document_type_type_2_type_1 = (
                    ResultPayloadVerificationProofOfAddressDocumentTypeType2Type1(data)
                )

                return document_type_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                document_type_type_3_type_1 = (
                    ResultPayloadVerificationProofOfAddressDocumentTypeType3Type1(data)
                )

                return document_type_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationProofOfAddressDocumentTypeType1,
                    ResultPayloadVerificationProofOfAddressDocumentTypeType2Type1,
                    ResultPayloadVerificationProofOfAddressDocumentTypeType3Type1,
                    Unset,
                ],
                data,
            )

        document_type = _parse_document_type(d.pop("document_type", UNSET))

        def _parse_issued_on(data: object) -> Union[None, Unset, datetime.date]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                issued_on_type_0 = isoparse(data).date()

                return issued_on_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.date], data)

        issued_on = _parse_issued_on(d.pop("issued_on", UNSET))

        def _parse_age_days(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        age_days = _parse_age_days(d.pop("age_days", UNSET))

        def _parse_max_age_days(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationProofOfAddressMaxAgeDaysType1,
            ResultPayloadVerificationProofOfAddressMaxAgeDaysType2Type1,
            ResultPayloadVerificationProofOfAddressMaxAgeDaysType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, int):
                    raise TypeError()
                max_age_days_type_1 = (
                    ResultPayloadVerificationProofOfAddressMaxAgeDaysType1(data)
                )

                return max_age_days_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, int):
                    raise TypeError()
                max_age_days_type_2_type_1 = (
                    ResultPayloadVerificationProofOfAddressMaxAgeDaysType2Type1(data)
                )

                return max_age_days_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, int):
                    raise TypeError()
                max_age_days_type_3_type_1 = (
                    ResultPayloadVerificationProofOfAddressMaxAgeDaysType3Type1(data)
                )

                return max_age_days_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationProofOfAddressMaxAgeDaysType1,
                    ResultPayloadVerificationProofOfAddressMaxAgeDaysType2Type1,
                    ResultPayloadVerificationProofOfAddressMaxAgeDaysType3Type1,
                    Unset,
                ],
                data,
            )

        max_age_days = _parse_max_age_days(d.pop("max_age_days", UNSET))

        def _parse_name_score(data: object) -> Union[None, Unset, float]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, float], data)

        name_score = _parse_name_score(d.pop("name_score", UNSET))

        def _parse_address_country(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        address_country = _parse_address_country(d.pop("address_country", UNSET))

        result_payload_verification_proof_of_address = cls(
            state=state,
            consistent=consistent,
            findings=findings,
            document_type=document_type,
            issued_on=issued_on,
            age_days=age_days,
            max_age_days=max_age_days,
            name_score=name_score,
            address_country=address_country,
        )

        result_payload_verification_proof_of_address.additional_properties = d
        return result_payload_verification_proof_of_address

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
