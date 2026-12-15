from enum import Enum


class ResultPayloadVerificationStatus(str, Enum):
    CHECK_ERROR = "CHECK_ERROR"
    COMPLETE = "COMPLETE"
    EXPIRED = "EXPIRED"
    FAILED = "FAILED"
    REVIEW_REQUIRED = "REVIEW_REQUIRED"

    def __str__(self) -> str:
        return str(self.value)
