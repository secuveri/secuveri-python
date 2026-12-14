from enum import Enum


class SessionLinkSentStatus(str, Enum):
    COOLDOWN = "cooldown"
    FAILED = "failed"
    QUEUED = "queued"
    SENT = "sent"
    UNAVAILABLE = "unavailable"

    def __str__(self) -> str:
        return str(self.value)
