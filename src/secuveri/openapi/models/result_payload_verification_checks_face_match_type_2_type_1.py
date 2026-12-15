from enum import Enum


class ResultPayloadVerificationChecksFaceMatchType2Type1(str, Enum):
    DISABLED = "DISABLED"
    ERROR = "ERROR"
    FAIL = "FAIL"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    NOT_RUN = "NOT_RUN"
    PASS = "PASS"
    PENDING = "PENDING"
    REVIEW = "REVIEW"

    def __str__(self) -> str:
        return str(self.value)
