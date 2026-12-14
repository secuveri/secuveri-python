from enum import Enum


class EstimateAgeFilesBodySandboxOutcome(str, Enum):
    NO_FACE = "no_face"
    OVER = "over"
    UNDER = "under"

    def __str__(self) -> str:
        return str(self.value)
