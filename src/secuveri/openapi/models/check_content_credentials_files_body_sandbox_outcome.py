from enum import Enum


class CheckContentCredentialsFilesBodySandboxOutcome(str, Enum):
    AI_GENERATED = "ai_generated"
    INVALID = "invalid"
    NO_MANIFEST = "no_manifest"
    TRUSTED = "trusted"

    def __str__(self) -> str:
        return str(self.value)
