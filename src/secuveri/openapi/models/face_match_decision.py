from enum import Enum


class FaceMatchDecision(str, Enum):
    MATCH = "MATCH"
    NO_FACE_IN_REFERENCE = "NO_FACE_IN_REFERENCE"
    NO_FACE_IN_SELFIE = "NO_FACE_IN_SELFIE"
    NO_MATCH = "NO_MATCH"

    def __str__(self) -> str:
        return str(self.value)
