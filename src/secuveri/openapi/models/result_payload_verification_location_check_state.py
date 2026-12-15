from enum import Enum


class ResultPayloadVerificationLocationCheckState(str, Enum):
    FAIL = "FAIL"
    PASS = "PASS"
    REVIEW = "REVIEW"

    def __str__(self) -> str:
        return str(self.value)
