from enum import Enum


class WorkflowInputOutcomeOverridesAdditionalProperty(str, Enum):
    APPROVE = "approve"
    DECLINE = "decline"
    REVIEW = "review"

    def __str__(self) -> str:
        return str(self.value)
