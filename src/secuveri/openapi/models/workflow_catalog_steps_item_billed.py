from enum import Enum


class WorkflowCatalogStepsItemBilled(str, Enum):
    INCLUDED = "included"
    PER_COMPANY = "per_company"
    PER_VERIFICATION = "per_verification"

    def __str__(self) -> str:
        return str(self.value)
