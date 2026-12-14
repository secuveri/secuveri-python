from enum import Enum


class ResultPayloadVerificationVerdictType2Type1(str, Enum):
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"

    def __str__(self) -> str:
        return str(self.value)
