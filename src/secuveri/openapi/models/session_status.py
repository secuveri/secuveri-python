from enum import Enum


class SessionStatus(str, Enum):
    CHECK_ERROR = "CHECK_ERROR"
    COMPLETE = "COMPLETE"
    CREATED = "CREATED"
    DOC_DONE = "DOC_DONE"
    DOC_PROCESSING = "DOC_PROCESSING"
    EXPIRED = "EXPIRED"
    FAILED = "FAILED"
    MRZ_FOUND = "MRZ_FOUND"
    NFC_PROCESSING = "NFC_PROCESSING"
    REVIEW_REQUIRED = "REVIEW_REQUIRED"
    SELFIE_DONE = "SELFIE_DONE"
    SELFIE_PROCESSING = "SELFIE_PROCESSING"

    def __str__(self) -> str:
        return str(self.value)
