from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.kyb_declaration_persons_item_control import (
    KybDeclarationPersonsItemControl,
)
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import Union
import datetime


T = TypeVar("T", bound="KybDeclarationPersonsItem")


@_attrs_define
class KybDeclarationPersonsItem:
    """
    Attributes:
        name (str):
        control (KybDeclarationPersonsItemControl):
        date_of_birth (Union[Unset, datetime.date]):
        nationality (Union[Unset, str]): ISO 3166-1 alpha-3
        address (Union[Unset, str]):
        ownership_pct (Union[Unset, float]):
        email (Union[Unset, str]):
        phone (Union[Unset, str]):
    """

    name: str
    control: KybDeclarationPersonsItemControl
    date_of_birth: Union[Unset, datetime.date] = UNSET
    nationality: Union[Unset, str] = UNSET
    address: Union[Unset, str] = UNSET
    ownership_pct: Union[Unset, float] = UNSET
    email: Union[Unset, str] = UNSET
    phone: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        control = self.control.value

        date_of_birth: Union[Unset, str] = UNSET
        if not isinstance(self.date_of_birth, Unset):
            date_of_birth = self.date_of_birth.isoformat()

        nationality = self.nationality

        address = self.address

        ownership_pct = self.ownership_pct

        email = self.email

        phone = self.phone

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "control": control,
            }
        )
        if date_of_birth is not UNSET:
            field_dict["date_of_birth"] = date_of_birth
        if nationality is not UNSET:
            field_dict["nationality"] = nationality
        if address is not UNSET:
            field_dict["address"] = address
        if ownership_pct is not UNSET:
            field_dict["ownership_pct"] = ownership_pct
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        control = KybDeclarationPersonsItemControl(d.pop("control"))

        _date_of_birth = d.pop("date_of_birth", UNSET)
        date_of_birth: Union[Unset, datetime.date]
        if isinstance(_date_of_birth, Unset):
            date_of_birth = UNSET
        else:
            date_of_birth = isoparse(_date_of_birth).date()

        nationality = d.pop("nationality", UNSET)

        address = d.pop("address", UNSET)

        ownership_pct = d.pop("ownership_pct", UNSET)

        email = d.pop("email", UNSET)

        phone = d.pop("phone", UNSET)

        kyb_declaration_persons_item = cls(
            name=name,
            control=control,
            date_of_birth=date_of_birth,
            nationality=nationality,
            address=address,
            ownership_pct=ownership_pct,
            email=email,
            phone=phone,
        )

        kyb_declaration_persons_item.additional_properties = d
        return kyb_declaration_persons_item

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
