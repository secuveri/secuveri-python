from enum import Enum


class AmlScreeningAdverseMediaHitsItemStageType2Type1(str, Enum):
    ALLEGED = "alleged"
    ARRESTED = "arrested"
    CHARGED = "charged"
    CLEARED = "cleared"
    CONVICTED = "convicted"
    INVESTIGATED = "investigated"
    SANCTIONED = "sanctioned"

    def __str__(self) -> str:
        return str(self.value)
