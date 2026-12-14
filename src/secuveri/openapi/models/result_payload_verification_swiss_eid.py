from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.result_payload_verification_swiss_eid_environment_type_1 import (
    ResultPayloadVerificationSwissEidEnvironmentType1,
)
from ..models.result_payload_verification_swiss_eid_environment_type_2_type_1 import (
    ResultPayloadVerificationSwissEidEnvironmentType2Type1,
)
from ..models.result_payload_verification_swiss_eid_environment_type_3_type_1 import (
    ResultPayloadVerificationSwissEidEnvironmentType3Type1,
)
from ..models.result_payload_verification_swiss_eid_failure_reasons_item import (
    ResultPayloadVerificationSwissEidFailureReasonsItem,
)
from ..models.result_payload_verification_swiss_eid_mode import (
    ResultPayloadVerificationSwissEidMode,
)
from ..models.result_payload_verification_swiss_eid_state import (
    ResultPayloadVerificationSwissEidState,
)
from ..models.result_payload_verification_swiss_eid_trust_source_type_1 import (
    ResultPayloadVerificationSwissEidTrustSourceType1,
)
from ..models.result_payload_verification_swiss_eid_trust_source_type_2_type_1 import (
    ResultPayloadVerificationSwissEidTrustSourceType2Type1,
)
from ..models.result_payload_verification_swiss_eid_trust_source_type_3_type_1 import (
    ResultPayloadVerificationSwissEidTrustSourceType3Type1,
)
from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union


T = TypeVar("T", bound="ResultPayloadVerificationSwissEid")


@_attrs_define
class ResultPayloadVerificationSwissEid:
    """Present when the Swiss e-ID was presented. Provenance only: the disclosed attributes stay in the full report.

    Attributes:
        state (Union[Unset, ResultPayloadVerificationSwissEidState]):
        mode (Union[Unset, ResultPayloadVerificationSwissEidMode]):
        environment (Union[None, ResultPayloadVerificationSwissEidEnvironmentType1,
            ResultPayloadVerificationSwissEidEnvironmentType2Type1, ResultPayloadVerificationSwissEidEnvironmentType3Type1,
            Unset]):
        beta (Union[Unset, bool]): A swiyu public-beta credential, which is not a proof of identity.
        notice (Union[Unset, str]): "Beta credential — not a proof of identity" when beta.
        issuer (Union[None, Unset, str]):
        trust_source (Union[None, ResultPayloadVerificationSwissEidTrustSourceType1,
            ResultPayloadVerificationSwissEidTrustSourceType2Type1, ResultPayloadVerificationSwissEidTrustSourceType3Type1,
            Unset]):
        credential_type (Union[None, Unset, str]):
        credential_status (Union[None, Unset, str]):
        holder_binding (Union[Unset, bool]):
        disclosed (Union[Unset, list[str]]):
        failure_reasons (Union[Unset, list[ResultPayloadVerificationSwissEidFailureReasonsItem]]): Why earlier
            presentations in this verification were refused.
    """

    state: Union[Unset, ResultPayloadVerificationSwissEidState] = UNSET
    mode: Union[Unset, ResultPayloadVerificationSwissEidMode] = UNSET
    environment: Union[
        None,
        ResultPayloadVerificationSwissEidEnvironmentType1,
        ResultPayloadVerificationSwissEidEnvironmentType2Type1,
        ResultPayloadVerificationSwissEidEnvironmentType3Type1,
        Unset,
    ] = UNSET
    beta: Union[Unset, bool] = UNSET
    notice: Union[Unset, str] = UNSET
    issuer: Union[None, Unset, str] = UNSET
    trust_source: Union[
        None,
        ResultPayloadVerificationSwissEidTrustSourceType1,
        ResultPayloadVerificationSwissEidTrustSourceType2Type1,
        ResultPayloadVerificationSwissEidTrustSourceType3Type1,
        Unset,
    ] = UNSET
    credential_type: Union[None, Unset, str] = UNSET
    credential_status: Union[None, Unset, str] = UNSET
    holder_binding: Union[Unset, bool] = UNSET
    disclosed: Union[Unset, list[str]] = UNSET
    failure_reasons: Union[
        Unset, list[ResultPayloadVerificationSwissEidFailureReasonsItem]
    ] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        state: Union[Unset, str] = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        mode: Union[Unset, str] = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        environment: Union[None, Unset, str]
        if isinstance(self.environment, Unset):
            environment = UNSET
        elif isinstance(
            self.environment, ResultPayloadVerificationSwissEidEnvironmentType1
        ):
            environment = self.environment.value
        elif isinstance(
            self.environment, ResultPayloadVerificationSwissEidEnvironmentType2Type1
        ):
            environment = self.environment.value
        elif isinstance(
            self.environment, ResultPayloadVerificationSwissEidEnvironmentType3Type1
        ):
            environment = self.environment.value
        else:
            environment = self.environment

        beta = self.beta

        notice = self.notice

        issuer: Union[None, Unset, str]
        if isinstance(self.issuer, Unset):
            issuer = UNSET
        else:
            issuer = self.issuer

        trust_source: Union[None, Unset, str]
        if isinstance(self.trust_source, Unset):
            trust_source = UNSET
        elif isinstance(
            self.trust_source, ResultPayloadVerificationSwissEidTrustSourceType1
        ):
            trust_source = self.trust_source.value
        elif isinstance(
            self.trust_source, ResultPayloadVerificationSwissEidTrustSourceType2Type1
        ):
            trust_source = self.trust_source.value
        elif isinstance(
            self.trust_source, ResultPayloadVerificationSwissEidTrustSourceType3Type1
        ):
            trust_source = self.trust_source.value
        else:
            trust_source = self.trust_source

        credential_type: Union[None, Unset, str]
        if isinstance(self.credential_type, Unset):
            credential_type = UNSET
        else:
            credential_type = self.credential_type

        credential_status: Union[None, Unset, str]
        if isinstance(self.credential_status, Unset):
            credential_status = UNSET
        else:
            credential_status = self.credential_status

        holder_binding = self.holder_binding

        disclosed: Union[Unset, list[str]] = UNSET
        if not isinstance(self.disclosed, Unset):
            disclosed = self.disclosed

        failure_reasons: Union[Unset, list[str]] = UNSET
        if not isinstance(self.failure_reasons, Unset):
            failure_reasons = []
            for failure_reasons_item_data in self.failure_reasons:
                failure_reasons_item = failure_reasons_item_data.value
                failure_reasons.append(failure_reasons_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if state is not UNSET:
            field_dict["state"] = state
        if mode is not UNSET:
            field_dict["mode"] = mode
        if environment is not UNSET:
            field_dict["environment"] = environment
        if beta is not UNSET:
            field_dict["beta"] = beta
        if notice is not UNSET:
            field_dict["notice"] = notice
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if trust_source is not UNSET:
            field_dict["trust_source"] = trust_source
        if credential_type is not UNSET:
            field_dict["credential_type"] = credential_type
        if credential_status is not UNSET:
            field_dict["credential_status"] = credential_status
        if holder_binding is not UNSET:
            field_dict["holder_binding"] = holder_binding
        if disclosed is not UNSET:
            field_dict["disclosed"] = disclosed
        if failure_reasons is not UNSET:
            field_dict["failure_reasons"] = failure_reasons

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _state = d.pop("state", UNSET)
        state: Union[Unset, ResultPayloadVerificationSwissEidState]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = ResultPayloadVerificationSwissEidState(_state)

        _mode = d.pop("mode", UNSET)
        mode: Union[Unset, ResultPayloadVerificationSwissEidMode]
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = ResultPayloadVerificationSwissEidMode(_mode)

        def _parse_environment(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationSwissEidEnvironmentType1,
            ResultPayloadVerificationSwissEidEnvironmentType2Type1,
            ResultPayloadVerificationSwissEidEnvironmentType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                environment_type_1 = ResultPayloadVerificationSwissEidEnvironmentType1(
                    data
                )

                return environment_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                environment_type_2_type_1 = (
                    ResultPayloadVerificationSwissEidEnvironmentType2Type1(data)
                )

                return environment_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                environment_type_3_type_1 = (
                    ResultPayloadVerificationSwissEidEnvironmentType3Type1(data)
                )

                return environment_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationSwissEidEnvironmentType1,
                    ResultPayloadVerificationSwissEidEnvironmentType2Type1,
                    ResultPayloadVerificationSwissEidEnvironmentType3Type1,
                    Unset,
                ],
                data,
            )

        environment = _parse_environment(d.pop("environment", UNSET))

        beta = d.pop("beta", UNSET)

        notice = d.pop("notice", UNSET)

        def _parse_issuer(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        issuer = _parse_issuer(d.pop("issuer", UNSET))

        def _parse_trust_source(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationSwissEidTrustSourceType1,
            ResultPayloadVerificationSwissEidTrustSourceType2Type1,
            ResultPayloadVerificationSwissEidTrustSourceType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trust_source_type_1 = ResultPayloadVerificationSwissEidTrustSourceType1(
                    data
                )

                return trust_source_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trust_source_type_2_type_1 = (
                    ResultPayloadVerificationSwissEidTrustSourceType2Type1(data)
                )

                return trust_source_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trust_source_type_3_type_1 = (
                    ResultPayloadVerificationSwissEidTrustSourceType3Type1(data)
                )

                return trust_source_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationSwissEidTrustSourceType1,
                    ResultPayloadVerificationSwissEidTrustSourceType2Type1,
                    ResultPayloadVerificationSwissEidTrustSourceType3Type1,
                    Unset,
                ],
                data,
            )

        trust_source = _parse_trust_source(d.pop("trust_source", UNSET))

        def _parse_credential_type(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        credential_type = _parse_credential_type(d.pop("credential_type", UNSET))

        def _parse_credential_status(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        credential_status = _parse_credential_status(d.pop("credential_status", UNSET))

        holder_binding = d.pop("holder_binding", UNSET)

        disclosed = cast(list[str], d.pop("disclosed", UNSET))

        failure_reasons = []
        _failure_reasons = d.pop("failure_reasons", UNSET)
        for failure_reasons_item_data in _failure_reasons or []:
            failure_reasons_item = ResultPayloadVerificationSwissEidFailureReasonsItem(
                failure_reasons_item_data
            )

            failure_reasons.append(failure_reasons_item)

        result_payload_verification_swiss_eid = cls(
            state=state,
            mode=mode,
            environment=environment,
            beta=beta,
            notice=notice,
            issuer=issuer,
            trust_source=trust_source,
            credential_type=credential_type,
            credential_status=credential_status,
            holder_binding=holder_binding,
            disclosed=disclosed,
            failure_reasons=failure_reasons,
        )

        result_payload_verification_swiss_eid.additional_properties = d
        return result_payload_verification_swiss_eid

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
