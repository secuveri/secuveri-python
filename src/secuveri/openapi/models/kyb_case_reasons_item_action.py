from enum import Enum


class KybCaseReasonsItemAction(str, Enum):
    DECLINE = "decline"
    REVIEW = "review"

    def __str__(self) -> str:
        return str(self.value)
