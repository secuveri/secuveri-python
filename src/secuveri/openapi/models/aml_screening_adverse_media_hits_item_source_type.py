from enum import Enum


class AmlScreeningAdverseMediaHitsItemSourceType(str, Enum):
    ENFORCEMENT = "enforcement"
    NEWS = "news"
    REFERENCE = "reference"
    REGULATOR_WARNING = "regulator_warning"

    def __str__(self) -> str:
        return str(self.value)
