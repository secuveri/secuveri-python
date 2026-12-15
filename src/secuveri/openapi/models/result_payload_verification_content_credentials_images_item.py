from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.result_payload_verification_content_credentials_images_item_source import (
    ResultPayloadVerificationContentCredentialsImagesItemSource,
)
from ..models.result_payload_verification_content_credentials_images_item_state import (
    ResultPayloadVerificationContentCredentialsImagesItemState,
)
from ..models.result_payload_verification_content_credentials_images_item_verdict_type_1 import (
    ResultPayloadVerificationContentCredentialsImagesItemVerdictType1,
)
from ..models.result_payload_verification_content_credentials_images_item_verdict_type_2_type_1 import (
    ResultPayloadVerificationContentCredentialsImagesItemVerdictType2Type1,
)
from ..models.result_payload_verification_content_credentials_images_item_verdict_type_3_type_1 import (
    ResultPayloadVerificationContentCredentialsImagesItemVerdictType3Type1,
)
from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union


T = TypeVar("T", bound="ResultPayloadVerificationContentCredentialsImagesItem")


@_attrs_define
class ResultPayloadVerificationContentCredentialsImagesItem:
    """
    Attributes:
        source (Union[Unset, ResultPayloadVerificationContentCredentialsImagesItemSource]): Which image: the document's
            front or back photo, or the uploaded proof of address.
        state (Union[Unset, ResultPayloadVerificationContentCredentialsImagesItemState]): NOT_APPLICABLE: the file
            cannot carry credentials here (a PDF). NOT_CHECKED: the check could not run; never held against the
            verification.
        verdict (Union[None, ResultPayloadVerificationContentCredentialsImagesItemVerdictType1,
            ResultPayloadVerificationContentCredentialsImagesItemVerdictType2Type1,
            ResultPayloadVerificationContentCredentialsImagesItemVerdictType3Type1, Unset]): trusted: unchanged and signed
            by a C2PA Trust List signer. valid_untrusted: unchanged, unknown signer. invalid: changed after signing or a
            broken signature. no_manifest: no credentials (common, not negative).
        ai_generated (Union[Unset, bool]): The credentials say the image was generated or composed with AI.
        edited (Union[Unset, bool]): The credentials record content edits or a composite.
        camera_capture (Union[Unset, bool]): Signed as a camera capture. A positive signal only.
        digital_source_type (Union[None, Unset, str]): IPTC digital source type, e.g. digitalCapture or
            trainedAlgorithmicMedia.
        signer (Union[None, Unset, str]): Organization of the signing certificate.
        claim_generator (Union[None, Unset, str]): Software that wrote the credentials.
        failure_codes (Union[Unset, list[str]]): C2PA validation failure codes.
    """

    source: Union[
        Unset, ResultPayloadVerificationContentCredentialsImagesItemSource
    ] = UNSET
    state: Union[Unset, ResultPayloadVerificationContentCredentialsImagesItemState] = (
        UNSET
    )
    verdict: Union[
        None,
        ResultPayloadVerificationContentCredentialsImagesItemVerdictType1,
        ResultPayloadVerificationContentCredentialsImagesItemVerdictType2Type1,
        ResultPayloadVerificationContentCredentialsImagesItemVerdictType3Type1,
        Unset,
    ] = UNSET
    ai_generated: Union[Unset, bool] = UNSET
    edited: Union[Unset, bool] = UNSET
    camera_capture: Union[Unset, bool] = UNSET
    digital_source_type: Union[None, Unset, str] = UNSET
    signer: Union[None, Unset, str] = UNSET
    claim_generator: Union[None, Unset, str] = UNSET
    failure_codes: Union[Unset, list[str]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source: Union[Unset, str] = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value

        state: Union[Unset, str] = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        verdict: Union[None, Unset, str]
        if isinstance(self.verdict, Unset):
            verdict = UNSET
        elif isinstance(
            self.verdict,
            ResultPayloadVerificationContentCredentialsImagesItemVerdictType1,
        ):
            verdict = self.verdict.value
        elif isinstance(
            self.verdict,
            ResultPayloadVerificationContentCredentialsImagesItemVerdictType2Type1,
        ):
            verdict = self.verdict.value
        elif isinstance(
            self.verdict,
            ResultPayloadVerificationContentCredentialsImagesItemVerdictType3Type1,
        ):
            verdict = self.verdict.value
        else:
            verdict = self.verdict

        ai_generated = self.ai_generated

        edited = self.edited

        camera_capture = self.camera_capture

        digital_source_type: Union[None, Unset, str]
        if isinstance(self.digital_source_type, Unset):
            digital_source_type = UNSET
        else:
            digital_source_type = self.digital_source_type

        signer: Union[None, Unset, str]
        if isinstance(self.signer, Unset):
            signer = UNSET
        else:
            signer = self.signer

        claim_generator: Union[None, Unset, str]
        if isinstance(self.claim_generator, Unset):
            claim_generator = UNSET
        else:
            claim_generator = self.claim_generator

        failure_codes: Union[Unset, list[str]] = UNSET
        if not isinstance(self.failure_codes, Unset):
            failure_codes = self.failure_codes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source is not UNSET:
            field_dict["source"] = source
        if state is not UNSET:
            field_dict["state"] = state
        if verdict is not UNSET:
            field_dict["verdict"] = verdict
        if ai_generated is not UNSET:
            field_dict["ai_generated"] = ai_generated
        if edited is not UNSET:
            field_dict["edited"] = edited
        if camera_capture is not UNSET:
            field_dict["camera_capture"] = camera_capture
        if digital_source_type is not UNSET:
            field_dict["digital_source_type"] = digital_source_type
        if signer is not UNSET:
            field_dict["signer"] = signer
        if claim_generator is not UNSET:
            field_dict["claim_generator"] = claim_generator
        if failure_codes is not UNSET:
            field_dict["failure_codes"] = failure_codes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _source = d.pop("source", UNSET)
        source: Union[
            Unset, ResultPayloadVerificationContentCredentialsImagesItemSource
        ]
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = ResultPayloadVerificationContentCredentialsImagesItemSource(
                _source
            )

        _state = d.pop("state", UNSET)
        state: Union[Unset, ResultPayloadVerificationContentCredentialsImagesItemState]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = ResultPayloadVerificationContentCredentialsImagesItemState(_state)

        def _parse_verdict(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationContentCredentialsImagesItemVerdictType1,
            ResultPayloadVerificationContentCredentialsImagesItemVerdictType2Type1,
            ResultPayloadVerificationContentCredentialsImagesItemVerdictType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verdict_type_1 = (
                    ResultPayloadVerificationContentCredentialsImagesItemVerdictType1(
                        data
                    )
                )

                return verdict_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verdict_type_2_type_1 = ResultPayloadVerificationContentCredentialsImagesItemVerdictType2Type1(
                    data
                )

                return verdict_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verdict_type_3_type_1 = ResultPayloadVerificationContentCredentialsImagesItemVerdictType3Type1(
                    data
                )

                return verdict_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationContentCredentialsImagesItemVerdictType1,
                    ResultPayloadVerificationContentCredentialsImagesItemVerdictType2Type1,
                    ResultPayloadVerificationContentCredentialsImagesItemVerdictType3Type1,
                    Unset,
                ],
                data,
            )

        verdict = _parse_verdict(d.pop("verdict", UNSET))

        ai_generated = d.pop("ai_generated", UNSET)

        edited = d.pop("edited", UNSET)

        camera_capture = d.pop("camera_capture", UNSET)

        def _parse_digital_source_type(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        digital_source_type = _parse_digital_source_type(
            d.pop("digital_source_type", UNSET)
        )

        def _parse_signer(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        signer = _parse_signer(d.pop("signer", UNSET))

        def _parse_claim_generator(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        claim_generator = _parse_claim_generator(d.pop("claim_generator", UNSET))

        failure_codes = cast(list[str], d.pop("failure_codes", UNSET))

        result_payload_verification_content_credentials_images_item = cls(
            source=source,
            state=state,
            verdict=verdict,
            ai_generated=ai_generated,
            edited=edited,
            camera_capture=camera_capture,
            digital_source_type=digital_source_type,
            signer=signer,
            claim_generator=claim_generator,
            failure_codes=failure_codes,
        )

        result_payload_verification_content_credentials_images_item.additional_properties = d
        return result_payload_verification_content_credentials_images_item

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
