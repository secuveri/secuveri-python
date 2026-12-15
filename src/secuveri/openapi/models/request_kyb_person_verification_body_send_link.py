from enum import Enum


class RequestKybPersonVerificationBodySendLink(str, Enum):
    EMAIL = "email"
    SMS = "sms"

    def __str__(self) -> str:
        return str(self.value)
