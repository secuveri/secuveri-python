from enum import Enum


class ResultPayloadVerificationBeneficialOwnerConfirmationMethodType2Type1(str, Enum):
    ONE_TIME_CODE = "one_time_code"

    def __str__(self) -> str:
        return str(self.value)
