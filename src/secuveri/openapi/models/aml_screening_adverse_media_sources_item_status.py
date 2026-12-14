from enum import Enum


class AmlScreeningAdverseMediaSourcesItemStatus(str, Enum):
    FAILED = "failed"
    OK = "ok"
    SKIPPED = "skipped"

    def __str__(self) -> str:
        return str(self.value)
