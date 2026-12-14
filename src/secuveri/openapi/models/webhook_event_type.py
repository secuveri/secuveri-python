from enum import Enum


class WebhookEventType(str, Enum):
    DOCUMENTS_VERIFY_COMPLETED = "documents.verify.completed"
    KYB_CASE_COMPLETED = "kyb_case.completed"
    KYB_CASE_REVIEWED = "kyb_case.reviewed"
    KYB_CASE_REVIEW_REQUIRED = "kyb_case.review_required"
    PROOF_OF_ADDRESS_READ_COMPLETED = "proof_of_address.read.completed"
    VERIFICATION_COMPLETED = "verification.completed"
    VERIFICATION_EXPIRED = "verification.expired"
    VERIFICATION_RETENTION_DUE = "verification.retention_due"
    VERIFICATION_REVIEWED = "verification.reviewed"
    VERIFICATION_REVIEW_REQUIRED = "verification.review_required"
    WEBHOOK_TEST = "webhook.test"

    def __str__(self) -> str:
        return str(self.value)
