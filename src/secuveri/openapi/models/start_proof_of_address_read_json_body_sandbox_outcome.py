from enum import Enum


class StartProofOfAddressReadJsonBodySandboxOutcome(str, Enum):
    PASS = "pass"
    REVIEW = "review"
    UNREADABLE = "unreadable"

    def __str__(self) -> str:
        return str(self.value)
