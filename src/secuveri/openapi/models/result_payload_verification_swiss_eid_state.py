from enum import Enum


class ResultPayloadVerificationSwissEidState(str, Enum):
    FAILED = "FAILED"
    PENDING = "PENDING"
    VERIFIED = "VERIFIED"

    def __str__(self) -> str:
        return str(self.value)
