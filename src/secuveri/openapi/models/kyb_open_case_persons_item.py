from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.kyb_open_case_persons_item_send_link import KybOpenCasePersonsItemSendLink
from ..types import UNSET, Unset
from typing import Union


T = TypeVar("T", bound="KybOpenCasePersonsItem")


@_attrs_define
class KybOpenCasePersonsItem:
    """
    Attributes:
        registry_person_id (Union[Unset, str]):
        email (Union[Unset, str]):
        phone (Union[Unset, str]):
        send_link (Union[Unset, KybOpenCasePersonsItemSendLink]):
    """

    registry_person_id: Union[Unset, str] = UNSET
    email: Union[Unset, str] = UNSET
    phone: Union[Unset, str] = UNSET
    send_link: Union[Unset, KybOpenCasePersonsItemSendLink] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        registry_person_id = self.registry_person_id

        email = self.email

        phone = self.phone

        send_link: Union[Unset, str] = UNSET
        if not isinstance(self.send_link, Unset):
            send_link = self.send_link.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if registry_person_id is not UNSET:
            field_dict["registry_person_id"] = registry_person_id
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone
        if send_link is not UNSET:
            field_dict["send_link"] = send_link

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        registry_person_id = d.pop("registry_person_id", UNSET)

        email = d.pop("email", UNSET)

        phone = d.pop("phone", UNSET)

        _send_link = d.pop("send_link", UNSET)
        send_link: Union[Unset, KybOpenCasePersonsItemSendLink]
        if isinstance(_send_link, Unset):
            send_link = UNSET
        else:
            send_link = KybOpenCasePersonsItemSendLink(_send_link)

        kyb_open_case_persons_item = cls(
            registry_person_id=registry_person_id,
            email=email,
            phone=phone,
            send_link=send_link,
        )

        kyb_open_case_persons_item.additional_properties = d
        return kyb_open_case_persons_item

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
