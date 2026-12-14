from enum import Enum


class GetWalletRequestResponse200Status(str, Enum):
    EXPIRED = "expired"
    FAILED = "failed"
    PENDING = "pending"
    SUCCESS = "success"

    def __str__(self) -> str:
        return str(self.value)
