from enum import Enum


class WorkflowCatalogCurrency(str, Enum):
    CHF = "CHF"

    def __str__(self) -> str:
        return str(self.value)
