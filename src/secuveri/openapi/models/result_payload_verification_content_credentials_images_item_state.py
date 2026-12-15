from enum import Enum


class ResultPayloadVerificationContentCredentialsImagesItemState(str, Enum):
    CHECKED = "CHECKED"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    NOT_CHECKED = "NOT_CHECKED"

    def __str__(self) -> str:
        return str(self.value)
