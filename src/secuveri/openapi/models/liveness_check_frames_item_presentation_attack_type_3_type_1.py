from enum import Enum


class LivenessCheckFramesItemPresentationAttackType3Type1(str, Enum):
    FAIL = "FAIL"
    PASS = "PASS"
    REVIEW = "REVIEW"

    def __str__(self) -> str:
        return str(self.value)
