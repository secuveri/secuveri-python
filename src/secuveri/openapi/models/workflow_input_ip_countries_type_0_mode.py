from enum import Enum


class WorkflowInputIpCountriesType0Mode(str, Enum):
    ALLOW = "allow"
    BLOCK = "block"

    def __str__(self) -> str:
        return str(self.value)
