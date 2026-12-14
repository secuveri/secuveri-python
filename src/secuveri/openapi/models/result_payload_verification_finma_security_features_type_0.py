from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.result_payload_verification_finma_security_features_type_0_state import (
    ResultPayloadVerificationFinmaSecurityFeaturesType0State,
)
from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
    from ..models.result_payload_verification_finma_security_features_type_0_selected_item import (
        ResultPayloadVerificationFinmaSecurityFeaturesType0SelectedItem,
    )


T = TypeVar("T", bound="ResultPayloadVerificationFinmaSecurityFeaturesType0")


@_attrs_define
class ResultPayloadVerificationFinmaSecurityFeaturesType0:
    """
    Attributes:
        state (Union[Unset, ResultPayloadVerificationFinmaSecurityFeaturesType0State]):
        seed (Union[None, Unset, str]): The session's 128-bit selection seed (hex).
        selected (Union[Unset, list['ResultPayloadVerificationFinmaSecurityFeaturesType0SelectedItem']]):
        available (Union[Unset, list[str]]):
    """

    state: Union[Unset, ResultPayloadVerificationFinmaSecurityFeaturesType0State] = (
        UNSET
    )
    seed: Union[None, Unset, str] = UNSET
    selected: Union[
        Unset, list["ResultPayloadVerificationFinmaSecurityFeaturesType0SelectedItem"]
    ] = UNSET
    available: Union[Unset, list[str]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.result_payload_verification_finma_security_features_type_0_selected_item import (
            ResultPayloadVerificationFinmaSecurityFeaturesType0SelectedItem,
        )

        state: Union[Unset, str] = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        seed: Union[None, Unset, str]
        if isinstance(self.seed, Unset):
            seed = UNSET
        else:
            seed = self.seed

        selected: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.selected, Unset):
            selected = []
            for selected_item_data in self.selected:
                selected_item = selected_item_data.to_dict()
                selected.append(selected_item)

        available: Union[Unset, list[str]] = UNSET
        if not isinstance(self.available, Unset):
            available = self.available

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if state is not UNSET:
            field_dict["state"] = state
        if seed is not UNSET:
            field_dict["seed"] = seed
        if selected is not UNSET:
            field_dict["selected"] = selected
        if available is not UNSET:
            field_dict["available"] = available

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.result_payload_verification_finma_security_features_type_0_selected_item import (
            ResultPayloadVerificationFinmaSecurityFeaturesType0SelectedItem,
        )

        d = dict(src_dict)
        _state = d.pop("state", UNSET)
        state: Union[Unset, ResultPayloadVerificationFinmaSecurityFeaturesType0State]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = ResultPayloadVerificationFinmaSecurityFeaturesType0State(_state)

        def _parse_seed(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        seed = _parse_seed(d.pop("seed", UNSET))

        selected = []
        _selected = d.pop("selected", UNSET)
        for selected_item_data in _selected or []:
            selected_item = ResultPayloadVerificationFinmaSecurityFeaturesType0SelectedItem.from_dict(
                selected_item_data
            )

            selected.append(selected_item)

        available = cast(list[str], d.pop("available", UNSET))

        result_payload_verification_finma_security_features_type_0 = cls(
            state=state,
            seed=seed,
            selected=selected,
            available=available,
        )

        result_payload_verification_finma_security_features_type_0.additional_properties = d
        return result_payload_verification_finma_security_features_type_0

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
