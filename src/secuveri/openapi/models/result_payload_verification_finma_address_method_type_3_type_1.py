from enum import Enum


class ResultPayloadVerificationFinmaAddressMethodType3Type1(str, Enum):
    DIGITAL_EVIDENCE = "digital_evidence"
    PROOF_OF_ADDRESS = "proof_of_address"

    def __str__(self) -> str:
        return str(self.value)
