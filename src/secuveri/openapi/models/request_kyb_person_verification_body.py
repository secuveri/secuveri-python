from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.request_kyb_person_verification_body_send_link import (
    RequestKybPersonVerificationBodySendLink,
)
from ..types import UNSET, Unset
from typing import Union


T = TypeVar("T", bound="RequestKybPersonVerificationBody")


@_attrs_define
class RequestKybPersonVerificationBody:
    """
    Attributes:
        email (Union[Unset, str]):
        phone (Union[Unset, str]): E.164, e.g. +41791234567
        send_link (Union[Unset, RequestKybPersonVerificationBodySendLink]):
    """

    email: Union[Unset, str] = UNSET
    phone: Union[Unset, str] = UNSET
    send_link: Union[Unset, RequestKybPersonVerificationBodySendLink] = UNSET

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        phone = self.phone

        send_link: Union[Unset, str] = UNSET
        if not isinstance(self.send_link, Unset):
            send_link = self.send_link.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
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
        email = d.pop("email", UNSET)

        phone = d.pop("phone", UNSET)

        _send_link = d.pop("send_link", UNSET)
        send_link: Union[Unset, RequestKybPersonVerificationBodySendLink]
        if isinstance(_send_link, Unset):
            send_link = UNSET
        else:
            send_link = RequestKybPersonVerificationBodySendLink(_send_link)

        request_kyb_person_verification_body = cls(
            email=email,
            phone=phone,
            send_link=send_link,
        )

        return request_kyb_person_verification_body
