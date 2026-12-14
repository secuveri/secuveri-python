from enum import Enum


class ResultPayloadVerificationHealthInsuranceCardStateType3Type1(str, Enum):
    ERROR = "ERROR"
    PASS = "PASS"
    PROCESSING = "PROCESSING"
    REVIEW = "REVIEW"
    TAMPER_CHECK = "TAMPER_CHECK"
    UPLOADED = "UPLOADED"

    def __str__(self) -> str:
        return str(self.value)
