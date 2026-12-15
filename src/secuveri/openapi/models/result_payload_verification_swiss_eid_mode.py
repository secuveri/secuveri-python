from enum import Enum


class ResultPayloadVerificationSwissEidMode(str, Enum):
    AGE = "age"
    IDENTITY = "identity"

    def __str__(self) -> str:
        return str(self.value)
