from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.kyb_case_reasons_item_action import KybCaseReasonsItemAction
from ..types import UNSET, Unset
from typing import Union


T = TypeVar("T", bound="KybCaseReasonsItem")


@_attrs_define
class KybCaseReasonsItem:
    """
    Attributes:
        code (Union[Unset, str]):
        action (Union[Unset, KybCaseReasonsItemAction]):
    """

    code: Union[Unset, str] = UNSET
    action: Union[Unset, KybCaseReasonsItemAction] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        action: Union[Unset, str] = UNSET
        if not isinstance(self.action, Unset):
            action = self.action.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if code is not UNSET:
            field_dict["code"] = code
        if action is not UNSET:
            field_dict["action"] = action

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code", UNSET)

        _action = d.pop("action", UNSET)
        action: Union[Unset, KybCaseReasonsItemAction]
        if isinstance(_action, Unset):
            action = UNSET
        else:
            action = KybCaseReasonsItemAction(_action)

        kyb_case_reasons_item = cls(
            code=code,
            action=action,
        )

        kyb_case_reasons_item.additional_properties = d
        return kyb_case_reasons_item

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
