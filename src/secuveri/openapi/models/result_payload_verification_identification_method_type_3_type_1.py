from enum import Enum


class ResultPayloadVerificationIdentificationMethodType3Type1(str, Enum):
    DOCUMENT = "document"
    FACE_CHECK = "face_check"
    NFC = "nfc"
    REUSABLE_CREDENTIAL = "reusable_credential"
    SWISS_EID = "swiss_eid"
    SWISS_EID_AGE = "swiss_eid_age"

    def __str__(self) -> str:
        return str(self.value)
