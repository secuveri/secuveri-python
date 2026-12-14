from enum import Enum


class StartDocumentVerificationJsonBodySandboxOutcome(str, Enum):
    FAIL = "fail"
    PASS = "pass"
    REVIEW = "review"

    def __str__(self) -> str:
        return str(self.value)
