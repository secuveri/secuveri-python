from enum import Enum


class CreateSessionTypeType2Type1(str, Enum):
    REAUTH = "reauth"
    VERIFICATION = "verification"

    def __str__(self) -> str:
        return str(self.value)
