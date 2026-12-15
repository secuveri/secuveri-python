from enum import IntEnum


class FinmaRecordRecordVersion(IntEnum):
    VALUE_1 = 1

    def __str__(self) -> str:
        return str(self.value)
