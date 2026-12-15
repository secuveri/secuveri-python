from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.content_credentials_check_state import ContentCredentialsCheckState
from ..models.content_credentials_check_verdict_type_1 import (
    ContentCredentialsCheckVerdictType1,
)
from ..models.content_credentials_check_verdict_type_2_type_1 import (
    ContentCredentialsCheckVerdictType2Type1,
)
from ..models.content_credentials_check_verdict_type_3_type_1 import (
    ContentCredentialsCheckVerdictType3Type1,
)
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import cast, Union
from typing import Union
from uuid import UUID
import datetime


T = TypeVar("T", bound="ContentCredentialsCheck")


@_attrs_define
class ContentCredentialsCheck:
    """
    Attributes:
        check_id (Union[Unset, UUID]):
        product (Union[Unset, str]):
        environment (Union[None, Unset, str]):
        sandbox (Union[Unset, bool]):
        checked_at (Union[Unset, datetime.datetime]):
        reference_id (Union[Unset, str]):
        signed_result (Union[Unset, str]): The same answer as an ES256 JWS, verifiable with /.well-known/jwks.json.
        state (Union[Unset, ContentCredentialsCheckState]):
        reason (Union[None, Unset, str]):
        verdict (Union[ContentCredentialsCheckVerdictType1, ContentCredentialsCheckVerdictType2Type1,
            ContentCredentialsCheckVerdictType3Type1, None, Unset]):
        signer (Union[None, Unset, str]):
        issuer (Union[None, Unset, str]):
        claim_generator (Union[None, Unset, str]):
        signed_at (Union[None, Unset, str]):
        digital_source_type (Union[None, Unset, str]):
        actions (Union[Unset, list[str]]):
        ai_generated (Union[Unset, bool]):
        edited (Union[Unset, bool]):
        camera_capture (Union[Unset, bool]):
        failure_codes (Union[Unset, list[str]]):
    """

    check_id: Union[Unset, UUID] = UNSET
    product: Union[Unset, str] = UNSET
    environment: Union[None, Unset, str] = UNSET
    sandbox: Union[Unset, bool] = UNSET
    checked_at: Union[Unset, datetime.datetime] = UNSET
    reference_id: Union[Unset, str] = UNSET
    signed_result: Union[Unset, str] = UNSET
    state: Union[Unset, ContentCredentialsCheckState] = UNSET
    reason: Union[None, Unset, str] = UNSET
    verdict: Union[
        ContentCredentialsCheckVerdictType1,
        ContentCredentialsCheckVerdictType2Type1,
        ContentCredentialsCheckVerdictType3Type1,
        None,
        Unset,
    ] = UNSET
    signer: Union[None, Unset, str] = UNSET
    issuer: Union[None, Unset, str] = UNSET
    claim_generator: Union[None, Unset, str] = UNSET
    signed_at: Union[None, Unset, str] = UNSET
    digital_source_type: Union[None, Unset, str] = UNSET
    actions: Union[Unset, list[str]] = UNSET
    ai_generated: Union[Unset, bool] = UNSET
    edited: Union[Unset, bool] = UNSET
    camera_capture: Union[Unset, bool] = UNSET
    failure_codes: Union[Unset, list[str]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        reason: Union[None, Unset, str]
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        verdict: Union[None, Unset, str]
        if isinstance(self.verdict, Unset):
            verdict = UNSET
        elif isinstance(self.verdict, ContentCredentialsCheckVerdictType1):
            verdict = self.verdict.value
        elif isinstance(self.verdict, ContentCredentialsCheckVerdictType2Type1):
            verdict = self.verdict.value
        elif isinstance(self.verdict, ContentCredentialsCheckVerdictType3Type1):
            verdict = self.verdict.value
        else:
            verdict = self.verdict

        signer: Union[None, Unset, str]
        if isinstance(self.signer, Unset):
            signer = UNSET
        else:
            signer = self.signer

        issuer: Union[None, Unset, str]
        if isinstance(self.issuer, Unset):
            issuer = UNSET
        else:
            issuer = self.issuer

        claim_generator: Union[None, Unset, str]
        if isinstance(self.claim_generator, Unset):
            claim_generator = UNSET
        else:
            claim_generator = self.claim_generator

        signed_at: Union[None, Unset, str]
        if isinstance(self.signed_at, Unset):
            signed_at = UNSET
        else:
            signed_at = self.signed_at

        digital_source_type: Union[None, Unset, str]
        if isinstance(self.digital_source_type, Unset):
            digital_source_type = UNSET
        else:
            digital_source_type = self.digital_source_type

        actions: Union[Unset, list[str]] = UNSET
        if not isinstance(self.actions, Unset):
            actions = self.actions

        ai_generated = self.ai_generated

        edited = self.edited

        camera_capture = self.camera_capture

        failure_codes: Union[Unset, list[str]] = UNSET
        if not isinstance(self.failure_codes, Unset):
            failure_codes = self.failure_codes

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
        if reason is not UNSET:
            field_dict["reason"] = reason
        if verdict is not UNSET:
            field_dict["verdict"] = verdict
        if signer is not UNSET:
            field_dict["signer"] = signer
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if claim_generator is not UNSET:
            field_dict["claim_generator"] = claim_generator
        if signed_at is not UNSET:
            field_dict["signed_at"] = signed_at
        if digital_source_type is not UNSET:
            field_dict["digital_source_type"] = digital_source_type
        if actions is not UNSET:
            field_dict["actions"] = actions
        if ai_generated is not UNSET:
            field_dict["ai_generated"] = ai_generated
        if edited is not UNSET:
            field_dict["edited"] = edited
        if camera_capture is not UNSET:
            field_dict["camera_capture"] = camera_capture
        if failure_codes is not UNSET:
            field_dict["failure_codes"] = failure_codes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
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
        state: Union[Unset, ContentCredentialsCheckState]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = ContentCredentialsCheckState(_state)

        def _parse_reason(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        reason = _parse_reason(d.pop("reason", UNSET))

        def _parse_verdict(
            data: object,
        ) -> Union[
            ContentCredentialsCheckVerdictType1,
            ContentCredentialsCheckVerdictType2Type1,
            ContentCredentialsCheckVerdictType3Type1,
            None,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verdict_type_1 = ContentCredentialsCheckVerdictType1(data)

                return verdict_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verdict_type_2_type_1 = ContentCredentialsCheckVerdictType2Type1(data)

                return verdict_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verdict_type_3_type_1 = ContentCredentialsCheckVerdictType3Type1(data)

                return verdict_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    ContentCredentialsCheckVerdictType1,
                    ContentCredentialsCheckVerdictType2Type1,
                    ContentCredentialsCheckVerdictType3Type1,
                    None,
                    Unset,
                ],
                data,
            )

        verdict = _parse_verdict(d.pop("verdict", UNSET))

        def _parse_signer(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        signer = _parse_signer(d.pop("signer", UNSET))

        def _parse_issuer(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        issuer = _parse_issuer(d.pop("issuer", UNSET))

        def _parse_claim_generator(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        claim_generator = _parse_claim_generator(d.pop("claim_generator", UNSET))

        def _parse_signed_at(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        signed_at = _parse_signed_at(d.pop("signed_at", UNSET))

        def _parse_digital_source_type(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        digital_source_type = _parse_digital_source_type(
            d.pop("digital_source_type", UNSET)
        )

        actions = cast(list[str], d.pop("actions", UNSET))

        ai_generated = d.pop("ai_generated", UNSET)

        edited = d.pop("edited", UNSET)

        camera_capture = d.pop("camera_capture", UNSET)

        failure_codes = cast(list[str], d.pop("failure_codes", UNSET))

        content_credentials_check = cls(
            check_id=check_id,
            product=product,
            environment=environment,
            sandbox=sandbox,
            checked_at=checked_at,
            reference_id=reference_id,
            signed_result=signed_result,
            state=state,
            reason=reason,
            verdict=verdict,
            signer=signer,
            issuer=issuer,
            claim_generator=claim_generator,
            signed_at=signed_at,
            digital_source_type=digital_source_type,
            actions=actions,
            ai_generated=ai_generated,
            edited=edited,
            camera_capture=camera_capture,
            failure_codes=failure_codes,
        )

        content_credentials_check.additional_properties = d
        return content_credentials_check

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
