from enum import Enum


class KybDeclarationKind(str, Enum):
    BENEFICIAL_OWNERS = "beneficial_owners"
    CONTROLLING_PERSONS = "controlling_persons"

    def __str__(self) -> str:
        return str(self.value)
