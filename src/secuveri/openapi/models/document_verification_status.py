from enum import Enum


class DocumentVerificationStatus(str, Enum):
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    PROCESSING = "PROCESSING"

    def __str__(self) -> str:
        return str(self.value)
