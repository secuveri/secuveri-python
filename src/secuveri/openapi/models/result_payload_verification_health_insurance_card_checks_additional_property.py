from enum import Enum


class ResultPayloadVerificationHealthInsuranceCardChecksAdditionalProperty(str, Enum):
    FAIL = "FAIL"
    NOT_RUN = "NOT_RUN"
    PASS = "PASS"
    UNREAD = "UNREAD"

    def __str__(self) -> str:
        return str(self.value)
