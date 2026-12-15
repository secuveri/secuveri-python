from enum import Enum


class LivenessCheckDecision(str, Enum):
    LIVE = "LIVE"
    NO_FACE = "NO_FACE"
    REVIEW = "REVIEW"
    SPOOF = "SPOOF"

    def __str__(self) -> str:
        return str(self.value)
