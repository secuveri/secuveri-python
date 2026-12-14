from enum import Enum


class ResultPayloadVerificationFinmaSecurityFeaturesType0State(str, Enum):
    FAIL = "FAIL"
    INSUFFICIENT = "INSUFFICIENT"
    PASS = "PASS"

    def __str__(self) -> str:
        return str(self.value)
