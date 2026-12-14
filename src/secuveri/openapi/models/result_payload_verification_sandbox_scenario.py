from enum import Enum


class ResultPayloadVerificationSandboxScenario(str, Enum):
    APPROVED = "approved"
    CHECK_ERROR = "check_error"
    DECLINED_EXPIRED = "declined_expired"
    DECLINED_FACE_MISMATCH = "declined_face_mismatch"
    DECLINED_TAMPERED = "declined_tampered"
    DECLINED_UNREADABLE = "declined_unreadable"
    REVIEW_AML = "review_aml"
    REVIEW_DOCUMENT = "review_document"
    REVIEW_LIVENESS = "review_liveness"

    def __str__(self) -> str:
        return str(self.value)
