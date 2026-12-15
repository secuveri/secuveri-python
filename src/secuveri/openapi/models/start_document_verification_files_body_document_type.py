from enum import Enum


class StartDocumentVerificationFilesBodyDocumentType(str, Enum):
    DRIVER_LICENSE = "DRIVER_LICENSE"
    NATIONAL_ID = "NATIONAL_ID"
    PASSPORT = "PASSPORT"
    RESIDENCE_PERMIT = "RESIDENCE_PERMIT"

    def __str__(self) -> str:
        return str(self.value)
