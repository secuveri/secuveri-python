from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.kyb_declaration_kind import KybDeclarationKind
from typing import cast
from typing import Literal, cast

if TYPE_CHECKING:
    from ..models.kyb_declaration_signer import KybDeclarationSigner
    from ..models.kyb_declaration_persons_item import KybDeclarationPersonsItem


T = TypeVar("T", bound="KybDeclaration")


@_attrs_define
class KybDeclaration:
    """
    Attributes:
        kind (KybDeclarationKind):
        persons (list['KybDeclarationPersonsItem']):
        signer (KybDeclarationSigner):
        confirmed (Literal[True]):
    """

    kind: KybDeclarationKind
    persons: list["KybDeclarationPersonsItem"]
    signer: "KybDeclarationSigner"
    confirmed: Literal[True]

    def to_dict(self) -> dict[str, Any]:
        from ..models.kyb_declaration_signer import KybDeclarationSigner
        from ..models.kyb_declaration_persons_item import KybDeclarationPersonsItem

        kind = self.kind.value

        persons = []
        for persons_item_data in self.persons:
            persons_item = persons_item_data.to_dict()
            persons.append(persons_item)

        signer = self.signer.to_dict()

        confirmed = self.confirmed

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "persons": persons,
                "signer": signer,
                "confirmed": confirmed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kyb_declaration_signer import KybDeclarationSigner
        from ..models.kyb_declaration_persons_item import KybDeclarationPersonsItem

        d = dict(src_dict)
        kind = KybDeclarationKind(d.pop("kind"))

        persons = []
        _persons = d.pop("persons")
        for persons_item_data in _persons:
            persons_item = KybDeclarationPersonsItem.from_dict(persons_item_data)

            persons.append(persons_item)

        signer = KybDeclarationSigner.from_dict(d.pop("signer"))

        confirmed = cast(Literal[True], d.pop("confirmed"))
        if confirmed != True:
            raise ValueError(f"confirmed must match const True, got '{confirmed}'")

        kyb_declaration = cls(
            kind=kind,
            persons=persons,
            signer=signer,
            confirmed=confirmed,
        )

        return kyb_declaration
