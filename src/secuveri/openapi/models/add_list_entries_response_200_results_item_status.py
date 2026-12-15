from enum import Enum


class AddListEntriesResponse200ResultsItemStatus(str, Enum):
    CREATED = "created"
    DUPLICATE = "duplicate"
    EXISTS = "exists"
    INVALID = "invalid"
    REACTIVATED = "reactivated"

    def __str__(self) -> str:
        return str(self.value)
