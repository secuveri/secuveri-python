from enum import Enum


class WebhookEventDataDecisionType2Type1(str, Enum):
    APPROVE = "APPROVE"
    REJECT = "REJECT"

    def __str__(self) -> str:
        return str(self.value)
