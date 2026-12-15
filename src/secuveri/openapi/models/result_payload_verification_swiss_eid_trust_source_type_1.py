from enum import Enum


class ResultPayloadVerificationSwissEidTrustSourceType1(str, Enum):
    REGISTRY = "registry"
    STATIC = "static"

    def __str__(self) -> str:
        return str(self.value)
