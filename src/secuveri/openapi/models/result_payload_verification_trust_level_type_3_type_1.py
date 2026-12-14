from enum import Enum


class ResultPayloadVerificationTrustLevelType3Type1(str, Enum):
    BASIC = "BASIC"
    HIGH = "HIGH"
    NONE = "NONE"
    STANDARD = "STANDARD"

    def __str__(self) -> str:
        return str(self.value)
