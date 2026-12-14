from enum import Enum


class FinmaRecordRequirementsItemOutcome(str, Enum):
    INFORMATION = "INFORMATION"
    MET = "MET"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    NOT_MET = "NOT_MET"
    NOT_SUPPORTED = "NOT_SUPPORTED"
    REVIEW = "REVIEW"

    def __str__(self) -> str:
        return str(self.value)
