from enum import Enum


class FinmaRecordIdentificationEquivalenceResult(str, Enum):
    IN_PERSON = "in_person"
    PENDING = "pending"
    SIMPLE_COPY = "simple_copy"

    def __str__(self) -> str:
        return str(self.value)
