from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.check_email_response_200_receives_mail import (
    CheckEmailResponse200ReceivesMail,
)
from ..types import UNSET, Unset
from typing import cast, Union
from typing import Union


T = TypeVar("T", bound="CheckEmailResponse200")


@_attrs_define
class CheckEmailResponse200:
    """
    Attributes:
        email (Union[Unset, str]):
        valid (Union[Unset, bool]):
        domain (Union[None, Unset, str]):
        disposable (Union[Unset, bool]):
        free_mail (Union[Unset, bool]):
        role_address (Union[Unset, bool]):
        receives_mail (Union[Unset, CheckEmailResponse200ReceivesMail]):
        business (Union[Unset, bool]):
    """

    email: Union[Unset, str] = UNSET
    valid: Union[Unset, bool] = UNSET
    domain: Union[None, Unset, str] = UNSET
    disposable: Union[Unset, bool] = UNSET
    free_mail: Union[Unset, bool] = UNSET
    role_address: Union[Unset, bool] = UNSET
    receives_mail: Union[Unset, CheckEmailResponse200ReceivesMail] = UNSET
    business: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        valid = self.valid

        domain: Union[None, Unset, str]
        if isinstance(self.domain, Unset):
            domain = UNSET
        else:
            domain = self.domain

        disposable = self.disposable

        free_mail = self.free_mail

        role_address = self.role_address

        receives_mail: Union[Unset, str] = UNSET
        if not isinstance(self.receives_mail, Unset):
            receives_mail = self.receives_mail.value

        business = self.business

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if email is not UNSET:
            field_dict["email"] = email
        if valid is not UNSET:
            field_dict["valid"] = valid
        if domain is not UNSET:
            field_dict["domain"] = domain
        if disposable is not UNSET:
            field_dict["disposable"] = disposable
        if free_mail is not UNSET:
            field_dict["free_mail"] = free_mail
        if role_address is not UNSET:
            field_dict["role_address"] = role_address
        if receives_mail is not UNSET:
            field_dict["receives_mail"] = receives_mail
        if business is not UNSET:
            field_dict["business"] = business

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email", UNSET)

        valid = d.pop("valid", UNSET)

        def _parse_domain(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        domain = _parse_domain(d.pop("domain", UNSET))

        disposable = d.pop("disposable", UNSET)

        free_mail = d.pop("free_mail", UNSET)

        role_address = d.pop("role_address", UNSET)

        _receives_mail = d.pop("receives_mail", UNSET)
        receives_mail: Union[Unset, CheckEmailResponse200ReceivesMail]
        if isinstance(_receives_mail, Unset):
            receives_mail = UNSET
        else:
            receives_mail = CheckEmailResponse200ReceivesMail(_receives_mail)

        business = d.pop("business", UNSET)

        check_email_response_200 = cls(
            email=email,
            valid=valid,
            domain=domain,
            disposable=disposable,
            free_mail=free_mail,
            role_address=role_address,
            receives_mail=receives_mail,
            business=business,
        )

        check_email_response_200.additional_properties = d
        return check_email_response_200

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
