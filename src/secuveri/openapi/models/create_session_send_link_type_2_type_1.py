from enum import Enum


class CreateSessionSendLinkType2Type1(str, Enum):
    EMAIL = "email"
    SMS = "sms"

    def __str__(self) -> str:
        return str(self.value)
