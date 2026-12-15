from enum import Enum


class ResultPayloadVerificationVideoIdentificationStopReasonType2Type1(str, Enum):
    DOUBT = "doubt"
    LEFT = "left"
    QUALITY = "quality"
    REDIRECTED = "redirected"

    def __str__(self) -> str:
        return str(self.value)
