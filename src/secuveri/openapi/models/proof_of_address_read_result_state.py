from enum import Enum


class ProofOfAddressReadResultState(str, Enum):
    ERROR = "ERROR"
    PASS = "PASS"
    REVIEW = "REVIEW"

    def __str__(self) -> str:
        return str(self.value)
