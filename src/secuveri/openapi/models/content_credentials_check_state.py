from enum import Enum


class ContentCredentialsCheckState(str, Enum):
    CHECKED = "CHECKED"
    NOT_APPLICABLE = "NOT_APPLICABLE"

    def __str__(self) -> str:
        return str(self.value)
