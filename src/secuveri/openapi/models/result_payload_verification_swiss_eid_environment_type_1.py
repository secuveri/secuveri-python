from enum import Enum


class ResultPayloadVerificationSwissEidEnvironmentType1(str, Enum):
    BETA = "beta"
    PRODUCTION = "production"

    def __str__(self) -> str:
        return str(self.value)
