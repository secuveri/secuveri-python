from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.result_payload_verification_checks_deepfake_type_1 import (
    ResultPayloadVerificationChecksDeepfakeType1,
)
from ..models.result_payload_verification_checks_deepfake_type_2_type_1 import (
    ResultPayloadVerificationChecksDeepfakeType2Type1,
)
from ..models.result_payload_verification_checks_deepfake_type_3_type_1 import (
    ResultPayloadVerificationChecksDeepfakeType3Type1,
)
from ..models.result_payload_verification_checks_document_type_1 import (
    ResultPayloadVerificationChecksDocumentType1,
)
from ..models.result_payload_verification_checks_document_type_2_type_1 import (
    ResultPayloadVerificationChecksDocumentType2Type1,
)
from ..models.result_payload_verification_checks_document_type_3_type_1 import (
    ResultPayloadVerificationChecksDocumentType3Type1,
)
from ..models.result_payload_verification_checks_face_match_type_1 import (
    ResultPayloadVerificationChecksFaceMatchType1,
)
from ..models.result_payload_verification_checks_face_match_type_2_type_1 import (
    ResultPayloadVerificationChecksFaceMatchType2Type1,
)
from ..models.result_payload_verification_checks_face_match_type_3_type_1 import (
    ResultPayloadVerificationChecksFaceMatchType3Type1,
)
from ..models.result_payload_verification_checks_liveness_type_1 import (
    ResultPayloadVerificationChecksLivenessType1,
)
from ..models.result_payload_verification_checks_liveness_type_2_type_1 import (
    ResultPayloadVerificationChecksLivenessType2Type1,
)
from ..models.result_payload_verification_checks_liveness_type_3_type_1 import (
    ResultPayloadVerificationChecksLivenessType3Type1,
)
from ..models.result_payload_verification_checks_morph_type_1 import (
    ResultPayloadVerificationChecksMorphType1,
)
from ..models.result_payload_verification_checks_morph_type_2_type_1 import (
    ResultPayloadVerificationChecksMorphType2Type1,
)
from ..models.result_payload_verification_checks_morph_type_3_type_1 import (
    ResultPayloadVerificationChecksMorphType3Type1,
)
from ..types import UNSET, Unset
from typing import cast, Union
from typing import Union


T = TypeVar("T", bound="ResultPayloadVerificationChecks")


@_attrs_define
class ResultPayloadVerificationChecks:
    """
    Attributes:
        document (Union[None, ResultPayloadVerificationChecksDocumentType1,
            ResultPayloadVerificationChecksDocumentType2Type1, ResultPayloadVerificationChecksDocumentType3Type1, Unset]):
        morph (Union[None, ResultPayloadVerificationChecksMorphType1, ResultPayloadVerificationChecksMorphType2Type1,
            ResultPayloadVerificationChecksMorphType3Type1, Unset]):
        liveness (Union[None, ResultPayloadVerificationChecksLivenessType1,
            ResultPayloadVerificationChecksLivenessType2Type1, ResultPayloadVerificationChecksLivenessType3Type1, Unset]):
        face_match (Union[None, ResultPayloadVerificationChecksFaceMatchType1,
            ResultPayloadVerificationChecksFaceMatchType2Type1, ResultPayloadVerificationChecksFaceMatchType3Type1, Unset]):
        deepfake (Union[None, ResultPayloadVerificationChecksDeepfakeType1,
            ResultPayloadVerificationChecksDeepfakeType2Type1, ResultPayloadVerificationChecksDeepfakeType3Type1, Unset]):
    """

    document: Union[
        None,
        ResultPayloadVerificationChecksDocumentType1,
        ResultPayloadVerificationChecksDocumentType2Type1,
        ResultPayloadVerificationChecksDocumentType3Type1,
        Unset,
    ] = UNSET
    morph: Union[
        None,
        ResultPayloadVerificationChecksMorphType1,
        ResultPayloadVerificationChecksMorphType2Type1,
        ResultPayloadVerificationChecksMorphType3Type1,
        Unset,
    ] = UNSET
    liveness: Union[
        None,
        ResultPayloadVerificationChecksLivenessType1,
        ResultPayloadVerificationChecksLivenessType2Type1,
        ResultPayloadVerificationChecksLivenessType3Type1,
        Unset,
    ] = UNSET
    face_match: Union[
        None,
        ResultPayloadVerificationChecksFaceMatchType1,
        ResultPayloadVerificationChecksFaceMatchType2Type1,
        ResultPayloadVerificationChecksFaceMatchType3Type1,
        Unset,
    ] = UNSET
    deepfake: Union[
        None,
        ResultPayloadVerificationChecksDeepfakeType1,
        ResultPayloadVerificationChecksDeepfakeType2Type1,
        ResultPayloadVerificationChecksDeepfakeType3Type1,
        Unset,
    ] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        document: Union[None, Unset, str]
        if isinstance(self.document, Unset):
            document = UNSET
        elif isinstance(self.document, ResultPayloadVerificationChecksDocumentType1):
            document = self.document.value
        elif isinstance(
            self.document, ResultPayloadVerificationChecksDocumentType2Type1
        ):
            document = self.document.value
        elif isinstance(
            self.document, ResultPayloadVerificationChecksDocumentType3Type1
        ):
            document = self.document.value
        else:
            document = self.document

        morph: Union[None, Unset, str]
        if isinstance(self.morph, Unset):
            morph = UNSET
        elif isinstance(self.morph, ResultPayloadVerificationChecksMorphType1):
            morph = self.morph.value
        elif isinstance(self.morph, ResultPayloadVerificationChecksMorphType2Type1):
            morph = self.morph.value
        elif isinstance(self.morph, ResultPayloadVerificationChecksMorphType3Type1):
            morph = self.morph.value
        else:
            morph = self.morph

        liveness: Union[None, Unset, str]
        if isinstance(self.liveness, Unset):
            liveness = UNSET
        elif isinstance(self.liveness, ResultPayloadVerificationChecksLivenessType1):
            liveness = self.liveness.value
        elif isinstance(
            self.liveness, ResultPayloadVerificationChecksLivenessType2Type1
        ):
            liveness = self.liveness.value
        elif isinstance(
            self.liveness, ResultPayloadVerificationChecksLivenessType3Type1
        ):
            liveness = self.liveness.value
        else:
            liveness = self.liveness

        face_match: Union[None, Unset, str]
        if isinstance(self.face_match, Unset):
            face_match = UNSET
        elif isinstance(self.face_match, ResultPayloadVerificationChecksFaceMatchType1):
            face_match = self.face_match.value
        elif isinstance(
            self.face_match, ResultPayloadVerificationChecksFaceMatchType2Type1
        ):
            face_match = self.face_match.value
        elif isinstance(
            self.face_match, ResultPayloadVerificationChecksFaceMatchType3Type1
        ):
            face_match = self.face_match.value
        else:
            face_match = self.face_match

        deepfake: Union[None, Unset, str]
        if isinstance(self.deepfake, Unset):
            deepfake = UNSET
        elif isinstance(self.deepfake, ResultPayloadVerificationChecksDeepfakeType1):
            deepfake = self.deepfake.value
        elif isinstance(
            self.deepfake, ResultPayloadVerificationChecksDeepfakeType2Type1
        ):
            deepfake = self.deepfake.value
        elif isinstance(
            self.deepfake, ResultPayloadVerificationChecksDeepfakeType3Type1
        ):
            deepfake = self.deepfake.value
        else:
            deepfake = self.deepfake

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if document is not UNSET:
            field_dict["document"] = document
        if morph is not UNSET:
            field_dict["morph"] = morph
        if liveness is not UNSET:
            field_dict["liveness"] = liveness
        if face_match is not UNSET:
            field_dict["face-match"] = face_match
        if deepfake is not UNSET:
            field_dict["deepfake"] = deepfake

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_document(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationChecksDocumentType1,
            ResultPayloadVerificationChecksDocumentType2Type1,
            ResultPayloadVerificationChecksDocumentType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                document_type_1 = ResultPayloadVerificationChecksDocumentType1(data)

                return document_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                document_type_2_type_1 = (
                    ResultPayloadVerificationChecksDocumentType2Type1(data)
                )

                return document_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                document_type_3_type_1 = (
                    ResultPayloadVerificationChecksDocumentType3Type1(data)
                )

                return document_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationChecksDocumentType1,
                    ResultPayloadVerificationChecksDocumentType2Type1,
                    ResultPayloadVerificationChecksDocumentType3Type1,
                    Unset,
                ],
                data,
            )

        document = _parse_document(d.pop("document", UNSET))

        def _parse_morph(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationChecksMorphType1,
            ResultPayloadVerificationChecksMorphType2Type1,
            ResultPayloadVerificationChecksMorphType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                morph_type_1 = ResultPayloadVerificationChecksMorphType1(data)

                return morph_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                morph_type_2_type_1 = ResultPayloadVerificationChecksMorphType2Type1(
                    data
                )

                return morph_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                morph_type_3_type_1 = ResultPayloadVerificationChecksMorphType3Type1(
                    data
                )

                return morph_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationChecksMorphType1,
                    ResultPayloadVerificationChecksMorphType2Type1,
                    ResultPayloadVerificationChecksMorphType3Type1,
                    Unset,
                ],
                data,
            )

        morph = _parse_morph(d.pop("morph", UNSET))

        def _parse_liveness(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationChecksLivenessType1,
            ResultPayloadVerificationChecksLivenessType2Type1,
            ResultPayloadVerificationChecksLivenessType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                liveness_type_1 = ResultPayloadVerificationChecksLivenessType1(data)

                return liveness_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                liveness_type_2_type_1 = (
                    ResultPayloadVerificationChecksLivenessType2Type1(data)
                )

                return liveness_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                liveness_type_3_type_1 = (
                    ResultPayloadVerificationChecksLivenessType3Type1(data)
                )

                return liveness_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationChecksLivenessType1,
                    ResultPayloadVerificationChecksLivenessType2Type1,
                    ResultPayloadVerificationChecksLivenessType3Type1,
                    Unset,
                ],
                data,
            )

        liveness = _parse_liveness(d.pop("liveness", UNSET))

        def _parse_face_match(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationChecksFaceMatchType1,
            ResultPayloadVerificationChecksFaceMatchType2Type1,
            ResultPayloadVerificationChecksFaceMatchType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                face_match_type_1 = ResultPayloadVerificationChecksFaceMatchType1(data)

                return face_match_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                face_match_type_2_type_1 = (
                    ResultPayloadVerificationChecksFaceMatchType2Type1(data)
                )

                return face_match_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                face_match_type_3_type_1 = (
                    ResultPayloadVerificationChecksFaceMatchType3Type1(data)
                )

                return face_match_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationChecksFaceMatchType1,
                    ResultPayloadVerificationChecksFaceMatchType2Type1,
                    ResultPayloadVerificationChecksFaceMatchType3Type1,
                    Unset,
                ],
                data,
            )

        face_match = _parse_face_match(d.pop("face-match", UNSET))

        def _parse_deepfake(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationChecksDeepfakeType1,
            ResultPayloadVerificationChecksDeepfakeType2Type1,
            ResultPayloadVerificationChecksDeepfakeType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                deepfake_type_1 = ResultPayloadVerificationChecksDeepfakeType1(data)

                return deepfake_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                deepfake_type_2_type_1 = (
                    ResultPayloadVerificationChecksDeepfakeType2Type1(data)
                )

                return deepfake_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                deepfake_type_3_type_1 = (
                    ResultPayloadVerificationChecksDeepfakeType3Type1(data)
                )

                return deepfake_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationChecksDeepfakeType1,
                    ResultPayloadVerificationChecksDeepfakeType2Type1,
                    ResultPayloadVerificationChecksDeepfakeType3Type1,
                    Unset,
                ],
                data,
            )

        deepfake = _parse_deepfake(d.pop("deepfake", UNSET))

        result_payload_verification_checks = cls(
            document=document,
            morph=morph,
            liveness=liveness,
            face_match=face_match,
            deepfake=deepfake,
        )

        result_payload_verification_checks.additional_properties = d
        return result_payload_verification_checks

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
