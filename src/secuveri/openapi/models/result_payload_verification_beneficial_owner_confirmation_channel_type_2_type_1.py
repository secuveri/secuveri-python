from enum import Enum


class ResultPayloadVerificationBeneficialOwnerConfirmationChannelType2Type1(str, Enum):
    EMAIL = "email"
    PHONE = "phone"

    def __str__(self) -> str:
        return str(self.value)
