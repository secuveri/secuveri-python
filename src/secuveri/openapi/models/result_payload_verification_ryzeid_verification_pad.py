from enum import Enum


class ResultPayloadVerificationRyzeidVerificationPad(str, Enum):
    FAIL = "FAIL"
    PASS = "PASS"
    UNAVAILABLE = "UNAVAILABLE"

    def __str__(self) -> str:
        return str(self.value)
