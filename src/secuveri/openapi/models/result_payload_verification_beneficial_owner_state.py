from enum import Enum


class ResultPayloadVerificationBeneficialOwnerState(str, Enum):
    CONFIRMED = "CONFIRMED"
    PENDING_CONFIRMATION = "PENDING_CONFIRMATION"

    def __str__(self) -> str:
        return str(self.value)
