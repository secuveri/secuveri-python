from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.kyb_open_case_language import KybOpenCaseLanguage
from ..types import UNSET, Unset
from typing import cast
from typing import Union
from uuid import UUID

if TYPE_CHECKING:
    from ..models.kyb_open_case_persons_item import KybOpenCasePersonsItem


T = TypeVar("T", bound="KybOpenCase")


@_attrs_define
class KybOpenCase:
    """
    Attributes:
        workflow_id (UUID):
        uid (Union[Unset, str]): Swiss UID, CHE-123.456.789 or CHE123456789.
        country (Union[Unset, str]): ISO 3166 alpha-2 country of the company's register; CH when left out. Other
            countries use their national register where one is connected (GET /v1/kyb/registers), otherwise GLEIF.
        registration_number (Union[Unset, str]): Company number in that country's register (e.g. 552032534 in France),
            an id from the search such as fr:552032534, or an LEI as lei:…
        name (Union[Unset, str]): Company name; with a UID it is compared with the registered name (KYB_NAME_MISMATCH).
        reference (Union[Unset, str]): Your id for the company; echoed back.
        persons (Union[Unset, list['KybOpenCasePersonsItem']]):
        language (Union[Unset, KybOpenCaseLanguage]): Language of legal form labels.
    """

    workflow_id: UUID
    uid: Union[Unset, str] = UNSET
    country: Union[Unset, str] = UNSET
    registration_number: Union[Unset, str] = UNSET
    name: Union[Unset, str] = UNSET
    reference: Union[Unset, str] = UNSET
    persons: Union[Unset, list["KybOpenCasePersonsItem"]] = UNSET
    language: Union[Unset, KybOpenCaseLanguage] = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.kyb_open_case_persons_item import KybOpenCasePersonsItem

        workflow_id = str(self.workflow_id)

        uid = self.uid

        country = self.country

        registration_number = self.registration_number

        name = self.name

        reference = self.reference

        persons: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.persons, Unset):
            persons = []
            for persons_item_data in self.persons:
                persons_item = persons_item_data.to_dict()
                persons.append(persons_item)

        language: Union[Unset, str] = UNSET
        if not isinstance(self.language, Unset):
            language = self.language.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workflow_id": workflow_id,
            }
        )
        if uid is not UNSET:
            field_dict["uid"] = uid
        if country is not UNSET:
            field_dict["country"] = country
        if registration_number is not UNSET:
            field_dict["registration_number"] = registration_number
        if name is not UNSET:
            field_dict["name"] = name
        if reference is not UNSET:
            field_dict["reference"] = reference
        if persons is not UNSET:
            field_dict["persons"] = persons
        if language is not UNSET:
            field_dict["language"] = language

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kyb_open_case_persons_item import KybOpenCasePersonsItem

        d = dict(src_dict)
        workflow_id = UUID(d.pop("workflow_id"))

        uid = d.pop("uid", UNSET)

        country = d.pop("country", UNSET)

        registration_number = d.pop("registration_number", UNSET)

        name = d.pop("name", UNSET)

        reference = d.pop("reference", UNSET)

        persons = []
        _persons = d.pop("persons", UNSET)
        for persons_item_data in _persons or []:
            persons_item = KybOpenCasePersonsItem.from_dict(persons_item_data)

            persons.append(persons_item)

        _language = d.pop("language", UNSET)
        language: Union[Unset, KybOpenCaseLanguage]
        if isinstance(_language, Unset):
            language = UNSET
        else:
            language = KybOpenCaseLanguage(_language)

        kyb_open_case = cls(
            workflow_id=workflow_id,
            uid=uid,
            country=country,
            registration_number=registration_number,
            name=name,
            reference=reference,
            persons=persons,
            language=language,
        )

        return kyb_open_case
