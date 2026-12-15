from enum import Enum


class AgeEstimateDecision(str, Enum):
    NOT_CONFIRMED = "NOT_CONFIRMED"
    NO_FACE = "NO_FACE"
    OVER_THRESHOLD = "OVER_THRESHOLD"

    def __str__(self) -> str:
        return str(self.value)
