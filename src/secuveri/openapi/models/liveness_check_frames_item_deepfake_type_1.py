from enum import Enum


class LivenessCheckFramesItemDeepfakeType1(str, Enum):
    PASS = "PASS"
    REVIEW = "REVIEW"

    def __str__(self) -> str:
        return str(self.value)
