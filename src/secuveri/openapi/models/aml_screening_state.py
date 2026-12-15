from enum import Enum


class AmlScreeningState(str, Enum):
    CLEAR = "CLEAR"
    POSSIBLE_MATCH = "POSSIBLE_MATCH"

    def __str__(self) -> str:
        return str(self.value)
