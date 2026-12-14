from enum import Enum


class MatchFacesFilesBodySandboxOutcome(str, Enum):
    MATCH = "match"
    NO_FACE = "no_face"
    NO_MATCH = "no_match"

    def __str__(self) -> str:
        return str(self.value)
