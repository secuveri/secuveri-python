from enum import Enum


class ResultPayloadVerificationRyzeidVerificationState(str, Enum):
    ERROR = "ERROR"
    FAIL = "FAIL"
    PASS = "PASS"

    def __str__(self) -> str:
        return str(self.value)
