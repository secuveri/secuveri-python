from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast, Union
from typing import Union


T = TypeVar("T", bound="CreateSessionExpectedDetailsType0")


@_attrs_define
class CreateSessionExpectedDetailsType0:
    """Who you expect. A field that disagrees with the document sends the verification to review (EXPECTED_DETAILS_REVIEW).
    Dates as YYYY-MM-DD, countries as ISO alpha-3. The address fields are not on identity documents and are never
    compared with them: the FINMA profile uses them for its digital address evidence (country against the IP country;
    Swiss postal code and locality against the official directory) when no proof of address was read.

        Attributes:
            first_name (Union[None, Unset, str]):
            last_name (Union[None, Unset, str]):
            date_of_birth (Union[None, Unset, str]):
            nationality (Union[None, Unset, str]):
            document_country (Union[None, Unset, str]):
            document_number (Union[None, Unset, str]):
            address_country (Union[None, Unset, str]):
            address_postal_code (Union[None, Unset, str]):
            address_locality (Union[None, Unset, str]):
    """

    first_name: Union[None, Unset, str] = UNSET
    last_name: Union[None, Unset, str] = UNSET
    date_of_birth: Union[None, Unset, str] = UNSET
    nationality: Union[None, Unset, str] = UNSET
    document_country: Union[None, Unset, str] = UNSET
    document_number: Union[None, Unset, str] = UNSET
    address_country: Union[None, Unset, str] = UNSET
    address_postal_code: Union[None, Unset, str] = UNSET
    address_locality: Union[None, Unset, str] = UNSET

    def to_dict(self) -> dict[str, Any]:
        first_name: Union[None, Unset, str]
        if isinstance(self.first_name, Unset):
            first_name = UNSET
        else:
            first_name = self.first_name

        last_name: Union[None, Unset, str]
        if isinstance(self.last_name, Unset):
            last_name = UNSET
        else:
            last_name = self.last_name

        date_of_birth: Union[None, Unset, str]
        if isinstance(self.date_of_birth, Unset):
            date_of_birth = UNSET
        else:
            date_of_birth = self.date_of_birth

        nationality: Union[None, Unset, str]
        if isinstance(self.nationality, Unset):
            nationality = UNSET
        else:
            nationality = self.nationality

        document_country: Union[None, Unset, str]
        if isinstance(self.document_country, Unset):
            document_country = UNSET
        else:
            document_country = self.document_country

        document_number: Union[None, Unset, str]
        if isinstance(self.document_number, Unset):
            document_number = UNSET
        else:
            document_number = self.document_number

        address_country: Union[None, Unset, str]
        if isinstance(self.address_country, Unset):
            address_country = UNSET
        else:
            address_country = self.address_country

        address_postal_code: Union[None, Unset, str]
        if isinstance(self.address_postal_code, Unset):
            address_postal_code = UNSET
        else:
            address_postal_code = self.address_postal_code

        address_locality: Union[None, Unset, str]
        if isinstance(self.address_locality, Unset):
            address_locality = UNSET
        else:
            address_locality = self.address_locality

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if date_of_birth is not UNSET:
            field_dict["date_of_birth"] = date_of_birth
        if nationality is not UNSET:
            field_dict["nationality"] = nationality
        if document_country is not UNSET:
            field_dict["document_country"] = document_country
        if document_number is not UNSET:
            field_dict["document_number"] = document_number
        if address_country is not UNSET:
            field_dict["address_country"] = address_country
        if address_postal_code is not UNSET:
            field_dict["address_postal_code"] = address_postal_code
        if address_locality is not UNSET:
            field_dict["address_locality"] = address_locality

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_first_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        first_name = _parse_first_name(d.pop("first_name", UNSET))

        def _parse_last_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        last_name = _parse_last_name(d.pop("last_name", UNSET))

        def _parse_date_of_birth(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        date_of_birth = _parse_date_of_birth(d.pop("date_of_birth", UNSET))

        def _parse_nationality(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        nationality = _parse_nationality(d.pop("nationality", UNSET))

        def _parse_document_country(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        document_country = _parse_document_country(d.pop("document_country", UNSET))

        def _parse_document_number(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        document_number = _parse_document_number(d.pop("document_number", UNSET))

        def _parse_address_country(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        address_country = _parse_address_country(d.pop("address_country", UNSET))

        def _parse_address_postal_code(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        address_postal_code = _parse_address_postal_code(
            d.pop("address_postal_code", UNSET)
        )

        def _parse_address_locality(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        address_locality = _parse_address_locality(d.pop("address_locality", UNSET))

        create_session_expected_details_type_0 = cls(
            first_name=first_name,
            last_name=last_name,
            date_of_birth=date_of_birth,
            nationality=nationality,
            document_country=document_country,
            document_number=document_number,
            address_country=address_country,
            address_postal_code=address_postal_code,
            address_locality=address_locality,
        )

        return create_session_expected_details_type_0
