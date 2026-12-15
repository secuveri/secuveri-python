from enum import Enum


class LivenessCheckMode(str, Enum):
    PASSIVE = "passive"

    def __str__(self) -> str:
        return str(self.value)
