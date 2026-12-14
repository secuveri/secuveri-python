from enum import Enum


class FinmaRecordKind(str, Enum):
    FINMA_2016_7_IDENTIFICATION_RECORD = "finma-2016-7-identification-record"

    def __str__(self) -> str:
        return str(self.value)
