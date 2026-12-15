from enum import Enum


class WorkflowInputLocationCountriesType0Mode(str, Enum):
    ALLOW = "allow"
    BLOCK = "block"

    def __str__(self) -> str:
        return str(self.value)
