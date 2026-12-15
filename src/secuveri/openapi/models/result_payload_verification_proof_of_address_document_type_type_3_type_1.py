from enum import Enum


class ResultPayloadVerificationProofOfAddressDocumentTypeType3Type1(str, Enum):
    BANK = "bank"
    GOVERNMENT = "government"
    IDENTITY_DOCUMENT = "identity_document"
    INSURANCE = "insurance"
    LEASE = "lease"
    OTHER = "other"
    TAX = "tax"
    TELECOM = "telecom"
    UTILITY = "utility"

    def __str__(self) -> str:
        return str(self.value)
