from enum import Enum


class ResultPayloadVerificationVideoIdentificationDecisionType2Type1(str, Enum):
    APPROVE = "APPROVE"
    REJECT = "REJECT"
    STOP = "STOP"

    def __str__(self) -> str:
        return str(self.value)
