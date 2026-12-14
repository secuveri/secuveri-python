from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.kyb_case_outstanding_item import KybCaseOutstandingItem
from ..models.kyb_case_status import KybCaseStatus
from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Literal, Union, cast
from typing import Union
from uuid import UUID

if TYPE_CHECKING:
    from ..models.kyb_case_signing_rules_item import KybCaseSigningRulesItem
    from ..models.kyb_case_reasons_item import KybCaseReasonsItem
    from ..models.kyb_case_company_screening_type_0 import KybCaseCompanyScreeningType0
    from ..models.kyb_case_company_type_0 import KybCaseCompanyType0
    from ..models.kyb_case_ubo_type_0 import KybCaseUboType0
    from ..models.kyb_case_documents_item import KybCaseDocumentsItem
    from ..models.kyb_case_persons_item import KybCasePersonsItem
    from ..models.kyb_case_declaration_type_0 import KybCaseDeclarationType0


T = TypeVar("T", bound="KybCase")


@_attrs_define
class KybCase:
    """
    Attributes:
        id (Union[Unset, UUID]):
        object_ (Union[Literal['kyb_case'], Unset]):
        status (Union[Unset, KybCaseStatus]):
        reasons (Union[Unset, list['KybCaseReasonsItem']]):
        outstanding (Union[Unset, list[KybCaseOutstandingItem]]): What an open case waits for.
        company (Union['KybCaseCompanyType0', None, Unset]): Register data: uid, name, legalForm, seat, canton, address,
            status, purpose, capital, publications.
        ubo (Union['KybCaseUboType0', None, Unset]): status identified | partial | none_identified | not_public,
            threshold_pct, declaration_required.
        signing_rules (Union[Unset, list['KybCaseSigningRulesItem']]):
        persons (Union[Unset, list['KybCasePersonsItem']]): Registered and declared persons with roles, signing_mode,
            is_signatory, is_ubo, ownership_pct, verification (status, verification_id) and screening.
        company_screening (Union['KybCaseCompanyScreeningType0', None, Unset]):
        declaration (Union['KybCaseDeclarationType0', None, Unset]):
        documents (Union[Unset, list['KybCaseDocumentsItem']]):
        declaration_url (Union[None, Unset, str]):
        signed_result (Union[Unset, str]): Decided cases only, when result signing is configured.
    """

    id: Union[Unset, UUID] = UNSET
    object_: Union[Literal["kyb_case"], Unset] = UNSET
    status: Union[Unset, KybCaseStatus] = UNSET
    reasons: Union[Unset, list["KybCaseReasonsItem"]] = UNSET
    outstanding: Union[Unset, list[KybCaseOutstandingItem]] = UNSET
    company: Union["KybCaseCompanyType0", None, Unset] = UNSET
    ubo: Union["KybCaseUboType0", None, Unset] = UNSET
    signing_rules: Union[Unset, list["KybCaseSigningRulesItem"]] = UNSET
    persons: Union[Unset, list["KybCasePersonsItem"]] = UNSET
    company_screening: Union["KybCaseCompanyScreeningType0", None, Unset] = UNSET
    declaration: Union["KybCaseDeclarationType0", None, Unset] = UNSET
    documents: Union[Unset, list["KybCaseDocumentsItem"]] = UNSET
    declaration_url: Union[None, Unset, str] = UNSET
    signed_result: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.kyb_case_signing_rules_item import KybCaseSigningRulesItem
        from ..models.kyb_case_reasons_item import KybCaseReasonsItem
        from ..models.kyb_case_company_screening_type_0 import (
            KybCaseCompanyScreeningType0,
        )
        from ..models.kyb_case_company_type_0 import KybCaseCompanyType0
        from ..models.kyb_case_ubo_type_0 import KybCaseUboType0
        from ..models.kyb_case_documents_item import KybCaseDocumentsItem
        from ..models.kyb_case_persons_item import KybCasePersonsItem
        from ..models.kyb_case_declaration_type_0 import KybCaseDeclarationType0

        id: Union[Unset, str] = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        object_ = self.object_

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        reasons: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.reasons, Unset):
            reasons = []
            for reasons_item_data in self.reasons:
                reasons_item = reasons_item_data.to_dict()
                reasons.append(reasons_item)

        outstanding: Union[Unset, list[str]] = UNSET
        if not isinstance(self.outstanding, Unset):
            outstanding = []
            for outstanding_item_data in self.outstanding:
                outstanding_item = outstanding_item_data.value
                outstanding.append(outstanding_item)

        company: Union[None, Unset, dict[str, Any]]
        if isinstance(self.company, Unset):
            company = UNSET
        elif isinstance(self.company, KybCaseCompanyType0):
            company = self.company.to_dict()
        else:
            company = self.company

        ubo: Union[None, Unset, dict[str, Any]]
        if isinstance(self.ubo, Unset):
            ubo = UNSET
        elif isinstance(self.ubo, KybCaseUboType0):
            ubo = self.ubo.to_dict()
        else:
            ubo = self.ubo

        signing_rules: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.signing_rules, Unset):
            signing_rules = []
            for signing_rules_item_data in self.signing_rules:
                signing_rules_item = signing_rules_item_data.to_dict()
                signing_rules.append(signing_rules_item)

        persons: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.persons, Unset):
            persons = []
            for persons_item_data in self.persons:
                persons_item = persons_item_data.to_dict()
                persons.append(persons_item)

        company_screening: Union[None, Unset, dict[str, Any]]
        if isinstance(self.company_screening, Unset):
            company_screening = UNSET
        elif isinstance(self.company_screening, KybCaseCompanyScreeningType0):
            company_screening = self.company_screening.to_dict()
        else:
            company_screening = self.company_screening

        declaration: Union[None, Unset, dict[str, Any]]
        if isinstance(self.declaration, Unset):
            declaration = UNSET
        elif isinstance(self.declaration, KybCaseDeclarationType0):
            declaration = self.declaration.to_dict()
        else:
            declaration = self.declaration

        documents: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.documents, Unset):
            documents = []
            for documents_item_data in self.documents:
                documents_item = documents_item_data.to_dict()
                documents.append(documents_item)

        declaration_url: Union[None, Unset, str]
        if isinstance(self.declaration_url, Unset):
            declaration_url = UNSET
        else:
            declaration_url = self.declaration_url

        signed_result = self.signed_result

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if object_ is not UNSET:
            field_dict["object"] = object_
        if status is not UNSET:
            field_dict["status"] = status
        if reasons is not UNSET:
            field_dict["reasons"] = reasons
        if outstanding is not UNSET:
            field_dict["outstanding"] = outstanding
        if company is not UNSET:
            field_dict["company"] = company
        if ubo is not UNSET:
            field_dict["ubo"] = ubo
        if signing_rules is not UNSET:
            field_dict["signing_rules"] = signing_rules
        if persons is not UNSET:
            field_dict["persons"] = persons
        if company_screening is not UNSET:
            field_dict["company_screening"] = company_screening
        if declaration is not UNSET:
            field_dict["declaration"] = declaration
        if documents is not UNSET:
            field_dict["documents"] = documents
        if declaration_url is not UNSET:
            field_dict["declaration_url"] = declaration_url
        if signed_result is not UNSET:
            field_dict["signed_result"] = signed_result

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kyb_case_signing_rules_item import KybCaseSigningRulesItem
        from ..models.kyb_case_reasons_item import KybCaseReasonsItem
        from ..models.kyb_case_company_screening_type_0 import (
            KybCaseCompanyScreeningType0,
        )
        from ..models.kyb_case_company_type_0 import KybCaseCompanyType0
        from ..models.kyb_case_ubo_type_0 import KybCaseUboType0
        from ..models.kyb_case_documents_item import KybCaseDocumentsItem
        from ..models.kyb_case_persons_item import KybCasePersonsItem
        from ..models.kyb_case_declaration_type_0 import KybCaseDeclarationType0

        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: Union[Unset, UUID]
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        object_ = cast(Union[Literal["kyb_case"], Unset], d.pop("object", UNSET))
        if object_ != "kyb_case" and not isinstance(object_, Unset):
            raise ValueError(f"object must match const 'kyb_case', got '{object_}'")

        _status = d.pop("status", UNSET)
        status: Union[Unset, KybCaseStatus]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = KybCaseStatus(_status)

        reasons = []
        _reasons = d.pop("reasons", UNSET)
        for reasons_item_data in _reasons or []:
            reasons_item = KybCaseReasonsItem.from_dict(reasons_item_data)

            reasons.append(reasons_item)

        outstanding = []
        _outstanding = d.pop("outstanding", UNSET)
        for outstanding_item_data in _outstanding or []:
            outstanding_item = KybCaseOutstandingItem(outstanding_item_data)

            outstanding.append(outstanding_item)

        def _parse_company(data: object) -> Union["KybCaseCompanyType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                company_type_0 = KybCaseCompanyType0.from_dict(data)

                return company_type_0
            except:  # noqa: E722
                pass
            return cast(Union["KybCaseCompanyType0", None, Unset], data)

        company = _parse_company(d.pop("company", UNSET))

        def _parse_ubo(data: object) -> Union["KybCaseUboType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ubo_type_0 = KybCaseUboType0.from_dict(data)

                return ubo_type_0
            except:  # noqa: E722
                pass
            return cast(Union["KybCaseUboType0", None, Unset], data)

        ubo = _parse_ubo(d.pop("ubo", UNSET))

        signing_rules = []
        _signing_rules = d.pop("signing_rules", UNSET)
        for signing_rules_item_data in _signing_rules or []:
            signing_rules_item = KybCaseSigningRulesItem.from_dict(
                signing_rules_item_data
            )

            signing_rules.append(signing_rules_item)

        persons = []
        _persons = d.pop("persons", UNSET)
        for persons_item_data in _persons or []:
            persons_item = KybCasePersonsItem.from_dict(persons_item_data)

            persons.append(persons_item)

        def _parse_company_screening(
            data: object,
        ) -> Union["KybCaseCompanyScreeningType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                company_screening_type_0 = KybCaseCompanyScreeningType0.from_dict(data)

                return company_screening_type_0
            except:  # noqa: E722
                pass
            return cast(Union["KybCaseCompanyScreeningType0", None, Unset], data)

        company_screening = _parse_company_screening(d.pop("company_screening", UNSET))

        def _parse_declaration(
            data: object,
        ) -> Union["KybCaseDeclarationType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                declaration_type_0 = KybCaseDeclarationType0.from_dict(data)

                return declaration_type_0
            except:  # noqa: E722
                pass
            return cast(Union["KybCaseDeclarationType0", None, Unset], data)

        declaration = _parse_declaration(d.pop("declaration", UNSET))

        documents = []
        _documents = d.pop("documents", UNSET)
        for documents_item_data in _documents or []:
            documents_item = KybCaseDocumentsItem.from_dict(documents_item_data)

            documents.append(documents_item)

        def _parse_declaration_url(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        declaration_url = _parse_declaration_url(d.pop("declaration_url", UNSET))

        signed_result = d.pop("signed_result", UNSET)

        kyb_case = cls(
            id=id,
            object_=object_,
            status=status,
            reasons=reasons,
            outstanding=outstanding,
            company=company,
            ubo=ubo,
            signing_rules=signing_rules,
            persons=persons,
            company_screening=company_screening,
            declaration=declaration,
            documents=documents,
            declaration_url=declaration_url,
            signed_result=signed_result,
        )

        kyb_case.additional_properties = d
        return kyb_case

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
