from enum import Enum


class ResultPayloadVerificationHealthInsuranceCardDocumentClass(str, Enum):
    CH_HEALTH_INSURANCE_CARD = "CH_HEALTH_INSURANCE_CARD"

    def __str__(self) -> str:
        return str(self.value)
