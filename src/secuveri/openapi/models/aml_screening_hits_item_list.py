from enum import Enum


class AmlScreeningHitsItemList(str, Enum):
    EU = "eu"
    OFAC = "ofac"
    PEP = "pep"
    SECO = "seco"
    UK = "uk"
    UN = "un"

    def __str__(self) -> str:
        return str(self.value)
