from enum import Enum


class AmlScreeningAdverseMediaState(str, Enum):
    CLEAR = "CLEAR"
    INCOMPLETE = "INCOMPLETE"
    POSSIBLE_MATCH = "POSSIBLE_MATCH"

    def __str__(self) -> str:
        return str(self.value)
