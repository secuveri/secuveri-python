from enum import Enum


class ResultPayloadVerificationSwissEidTrustSourceType2Type1(str, Enum):
    REGISTRY = "registry"
    STATIC = "static"

    def __str__(self) -> str:
        return str(self.value)
