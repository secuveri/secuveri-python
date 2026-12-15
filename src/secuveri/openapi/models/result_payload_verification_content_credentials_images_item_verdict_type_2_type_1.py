from enum import Enum


class ResultPayloadVerificationContentCredentialsImagesItemVerdictType2Type1(str, Enum):
    INVALID = "invalid"
    NO_MANIFEST = "no_manifest"
    TRUSTED = "trusted"
    VALID_UNTRUSTED = "valid_untrusted"

    def __str__(self) -> str:
        return str(self.value)
