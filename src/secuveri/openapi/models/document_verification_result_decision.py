from enum import Enum


class DocumentVerificationResultDecision(str, Enum):
    FAIL = "FAIL"
    PASS = "PASS"
    REVIEW = "REVIEW"

    def __str__(self) -> str:
        return str(self.value)
