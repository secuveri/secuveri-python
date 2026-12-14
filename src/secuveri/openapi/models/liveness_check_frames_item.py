from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.liveness_check_frames_item_deepfake_type_1 import (
    LivenessCheckFramesItemDeepfakeType1,
)
from ..models.liveness_check_frames_item_deepfake_type_2_type_1 import (
    LivenessCheckFramesItemDeepfakeType2Type1,
)
from ..models.liveness_check_frames_item_deepfake_type_3_type_1 import (
    LivenessCheckFramesItemDeepfakeType3Type1,
)
from ..models.liveness_check_frames_item_presentation_attack_type_1 import (
    LivenessCheckFramesItemPresentationAttackType1,
)
from ..models.liveness_check_frames_item_presentation_attack_type_2_type_1 import (
    LivenessCheckFramesItemPresentationAttackType2Type1,
)
from ..models.liveness_check_frames_item_presentation_attack_type_3_type_1 import (
    LivenessCheckFramesItemPresentationAttackType3Type1,
)
from ..types import UNSET, Unset
from typing import cast, Union
from typing import Union


T = TypeVar("T", bound="LivenessCheckFramesItem")


@_attrs_define
class LivenessCheckFramesItem:
    """
    Attributes:
        index (Union[Unset, int]):
        face_found (Union[Unset, bool]):
        presentation_attack (Union[LivenessCheckFramesItemPresentationAttackType1,
            LivenessCheckFramesItemPresentationAttackType2Type1, LivenessCheckFramesItemPresentationAttackType3Type1, None,
            Unset]):
        spoof_score (Union[None, Unset, float]): Higher is more likely an attack.
        deepfake (Union[LivenessCheckFramesItemDeepfakeType1, LivenessCheckFramesItemDeepfakeType2Type1,
            LivenessCheckFramesItemDeepfakeType3Type1, None, Unset]):
        deepfake_score (Union[None, Unset, float]):
    """

    index: Union[Unset, int] = UNSET
    face_found: Union[Unset, bool] = UNSET
    presentation_attack: Union[
        LivenessCheckFramesItemPresentationAttackType1,
        LivenessCheckFramesItemPresentationAttackType2Type1,
        LivenessCheckFramesItemPresentationAttackType3Type1,
        None,
        Unset,
    ] = UNSET
    spoof_score: Union[None, Unset, float] = UNSET
    deepfake: Union[
        LivenessCheckFramesItemDeepfakeType1,
        LivenessCheckFramesItemDeepfakeType2Type1,
        LivenessCheckFramesItemDeepfakeType3Type1,
        None,
        Unset,
    ] = UNSET
    deepfake_score: Union[None, Unset, float] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        index = self.index

        face_found = self.face_found

        presentation_attack: Union[None, Unset, str]
        if isinstance(self.presentation_attack, Unset):
            presentation_attack = UNSET
        elif isinstance(
            self.presentation_attack, LivenessCheckFramesItemPresentationAttackType1
        ):
            presentation_attack = self.presentation_attack.value
        elif isinstance(
            self.presentation_attack,
            LivenessCheckFramesItemPresentationAttackType2Type1,
        ):
            presentation_attack = self.presentation_attack.value
        elif isinstance(
            self.presentation_attack,
            LivenessCheckFramesItemPresentationAttackType3Type1,
        ):
            presentation_attack = self.presentation_attack.value
        else:
            presentation_attack = self.presentation_attack

        spoof_score: Union[None, Unset, float]
        if isinstance(self.spoof_score, Unset):
            spoof_score = UNSET
        else:
            spoof_score = self.spoof_score

        deepfake: Union[None, Unset, str]
        if isinstance(self.deepfake, Unset):
            deepfake = UNSET
        elif isinstance(self.deepfake, LivenessCheckFramesItemDeepfakeType1):
            deepfake = self.deepfake.value
        elif isinstance(self.deepfake, LivenessCheckFramesItemDeepfakeType2Type1):
            deepfake = self.deepfake.value
        elif isinstance(self.deepfake, LivenessCheckFramesItemDeepfakeType3Type1):
            deepfake = self.deepfake.value
        else:
            deepfake = self.deepfake

        deepfake_score: Union[None, Unset, float]
        if isinstance(self.deepfake_score, Unset):
            deepfake_score = UNSET
        else:
            deepfake_score = self.deepfake_score

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if index is not UNSET:
            field_dict["index"] = index
        if face_found is not UNSET:
            field_dict["face_found"] = face_found
        if presentation_attack is not UNSET:
            field_dict["presentation_attack"] = presentation_attack
        if spoof_score is not UNSET:
            field_dict["spoof_score"] = spoof_score
        if deepfake is not UNSET:
            field_dict["deepfake"] = deepfake
        if deepfake_score is not UNSET:
            field_dict["deepfake_score"] = deepfake_score

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        index = d.pop("index", UNSET)

        face_found = d.pop("face_found", UNSET)

        def _parse_presentation_attack(
            data: object,
        ) -> Union[
            LivenessCheckFramesItemPresentationAttackType1,
            LivenessCheckFramesItemPresentationAttackType2Type1,
            LivenessCheckFramesItemPresentationAttackType3Type1,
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
                presentation_attack_type_1 = (
                    LivenessCheckFramesItemPresentationAttackType1(data)
                )

                return presentation_attack_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                presentation_attack_type_2_type_1 = (
                    LivenessCheckFramesItemPresentationAttackType2Type1(data)
                )

                return presentation_attack_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                presentation_attack_type_3_type_1 = (
                    LivenessCheckFramesItemPresentationAttackType3Type1(data)
                )

                return presentation_attack_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    LivenessCheckFramesItemPresentationAttackType1,
                    LivenessCheckFramesItemPresentationAttackType2Type1,
                    LivenessCheckFramesItemPresentationAttackType3Type1,
                    None,
                    Unset,
                ],
                data,
            )

        presentation_attack = _parse_presentation_attack(
            d.pop("presentation_attack", UNSET)
        )

        def _parse_spoof_score(data: object) -> Union[None, Unset, float]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, float], data)

        spoof_score = _parse_spoof_score(d.pop("spoof_score", UNSET))

        def _parse_deepfake(
            data: object,
        ) -> Union[
            LivenessCheckFramesItemDeepfakeType1,
            LivenessCheckFramesItemDeepfakeType2Type1,
            LivenessCheckFramesItemDeepfakeType3Type1,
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
                deepfake_type_1 = LivenessCheckFramesItemDeepfakeType1(data)

                return deepfake_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                deepfake_type_2_type_1 = LivenessCheckFramesItemDeepfakeType2Type1(data)

                return deepfake_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                deepfake_type_3_type_1 = LivenessCheckFramesItemDeepfakeType3Type1(data)

                return deepfake_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    LivenessCheckFramesItemDeepfakeType1,
                    LivenessCheckFramesItemDeepfakeType2Type1,
                    LivenessCheckFramesItemDeepfakeType3Type1,
                    None,
                    Unset,
                ],
                data,
            )

        deepfake = _parse_deepfake(d.pop("deepfake", UNSET))

        def _parse_deepfake_score(data: object) -> Union[None, Unset, float]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, float], data)

        deepfake_score = _parse_deepfake_score(d.pop("deepfake_score", UNSET))

        liveness_check_frames_item = cls(
            index=index,
            face_found=face_found,
            presentation_attack=presentation_attack,
            spoof_score=spoof_score,
            deepfake=deepfake,
            deepfake_score=deepfake_score,
        )

        liveness_check_frames_item.additional_properties = d
        return liveness_check_frames_item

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
