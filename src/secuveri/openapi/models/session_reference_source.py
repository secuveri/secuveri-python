from enum import Enum


class SessionReferenceSource(str, Enum):
    STORED_CHIP = "stored_chip"
    STORED_DOCUMENT = "stored_document"
    STORED_SELFIE = "stored_selfie"

    def __str__(self) -> str:
        return str(self.value)
