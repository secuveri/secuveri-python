from enum import Enum


class KybDeclarationPersonsItemControl(str, Enum):
    MANAGEMENT = "management"
    OTHER_CONTROL = "other_control"
    OWNERSHIP = "ownership"

    def __str__(self) -> str:
        return str(self.value)
