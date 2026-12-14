from enum import Enum


class LivenessCheckFramesItemDeepfakeType3Type1(str, Enum):
    PASS = "PASS"
    REVIEW = "REVIEW"

    def __str__(self) -> str:
        return str(self.value)
