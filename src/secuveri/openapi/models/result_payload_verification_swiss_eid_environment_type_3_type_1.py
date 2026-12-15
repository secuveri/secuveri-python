from enum import Enum


class ResultPayloadVerificationSwissEidEnvironmentType3Type1(str, Enum):
    BETA = "beta"
    PRODUCTION = "production"

    def __str__(self) -> str:
        return str(self.value)
