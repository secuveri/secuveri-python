from enum import Enum


class ResultPayloadVerificationProofOfAddressStateType3Type1(str, Enum):
    ERROR = "ERROR"
    PASS = "PASS"
    PROCESSING = "PROCESSING"
    REVIEW = "REVIEW"
    UPLOADED = "UPLOADED"

    def __str__(self) -> str:
        return str(self.value)
