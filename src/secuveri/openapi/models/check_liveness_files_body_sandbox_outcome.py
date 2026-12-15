from enum import Enum


class CheckLivenessFilesBodySandboxOutcome(str, Enum):
    LIVE = "live"
    NO_FACE = "no_face"
    REVIEW = "review"
    SPOOF = "spoof"

    def __str__(self) -> str:
        return str(self.value)
