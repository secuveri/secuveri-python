from enum import Enum


class CheckEmailResponse200ReceivesMail(str, Enum):
    NO = "no"
    UNKNOWN = "unknown"
    YES = "yes"

    def __str__(self) -> str:
        return str(self.value)
