from enum import Enum


class ResultPayloadVerificationFinmaProfile(str, Enum):
    FINMA_2016_7 = "finma-2016-7"

    def __str__(self) -> str:
        return str(self.value)
