from enum import Enum


class ResultPayloadVerificationContentCredentialsImagesItemSource(str, Enum):
    DOCUMENT_BACK = "document_back"
    DOCUMENT_FRONT = "document_front"
    PROOF_OF_ADDRESS = "proof_of_address"

    def __str__(self) -> str:
        return str(self.value)
