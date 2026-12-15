from enum import Enum


class ResultPayloadVerificationFinmaAddressMethodType2Type1(str, Enum):
    DIGITAL_EVIDENCE = "digital_evidence"
    PROOF_OF_ADDRESS = "proof_of_address"

    def __str__(self) -> str:
        return str(self.value)
