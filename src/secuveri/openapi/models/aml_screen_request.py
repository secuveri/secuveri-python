from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union


T = TypeVar("T", bound="AmlScreenRequest")


@_attrs_define
class AmlScreenRequest:
    """name or names is required.

    Attributes:
        name (Union[Unset, str]):
        names (Union[Unset, list[str]]): Further spellings: aliases, maiden name.
        date_of_birth (Union[Unset, str]): YYYY-MM-DD.
        nationality (Union[Unset, str]): ISO alpha-3.
        document_number (Union[Unset, str]):
        include_peps (Union[Unset, bool]):  Default: True.
        include_adverse_media (Union[Unset, bool]): Also search adverse media (news, US DOJ releases, Wikidata, FINMA
            warning list, US SEC litigation releases and administrative proceedings, BaFin warnings and measures, ESMA
            sanctions register and MiCA register of non-compliant entities). Up to a minute; included in the screening
            price. Default: False.
        reference (Union[Unset, str]): Your id; echoed back and included in the encrypted saved response when
            Idempotency-Key is used.
    """

    name: Union[Unset, str] = UNSET
    names: Union[Unset, list[str]] = UNSET
    date_of_birth: Union[Unset, str] = UNSET
    nationality: Union[Unset, str] = UNSET
    document_number: Union[Unset, str] = UNSET
    include_peps: Union[Unset, bool] = True
    include_adverse_media: Union[Unset, bool] = False
    reference: Union[Unset, str] = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        names: Union[Unset, list[str]] = UNSET
        if not isinstance(self.names, Unset):
            names = self.names

        date_of_birth = self.date_of_birth

        nationality = self.nationality

        document_number = self.document_number

        include_peps = self.include_peps

        include_adverse_media = self.include_adverse_media

        reference = self.reference

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if names is not UNSET:
            field_dict["names"] = names
        if date_of_birth is not UNSET:
            field_dict["date_of_birth"] = date_of_birth
        if nationality is not UNSET:
            field_dict["nationality"] = nationality
        if document_number is not UNSET:
            field_dict["document_number"] = document_number
        if include_peps is not UNSET:
            field_dict["include_peps"] = include_peps
        if include_adverse_media is not UNSET:
            field_dict["include_adverse_media"] = include_adverse_media
        if reference is not UNSET:
            field_dict["reference"] = reference

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        names = cast(list[str], d.pop("names", UNSET))

        date_of_birth = d.pop("date_of_birth", UNSET)

        nationality = d.pop("nationality", UNSET)

        document_number = d.pop("document_number", UNSET)

        include_peps = d.pop("include_peps", UNSET)

        include_adverse_media = d.pop("include_adverse_media", UNSET)

        reference = d.pop("reference", UNSET)

        aml_screen_request = cls(
            name=name,
            names=names,
            date_of_birth=date_of_birth,
            nationality=nationality,
            document_number=document_number,
            include_peps=include_peps,
            include_adverse_media=include_adverse_media,
            reference=reference,
        )

        return aml_screen_request
