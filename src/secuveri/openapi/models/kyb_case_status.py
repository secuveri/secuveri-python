from enum import Enum


class KybCaseStatus(str, Enum):
    APPROVED = "approved"
    DECLINED = "declined"
    OPEN = "open"
    REVIEW_REQUIRED = "review_required"

    def __str__(self) -> str:
        return str(self.value)
