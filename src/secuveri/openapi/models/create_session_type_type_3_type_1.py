from enum import Enum


class CreateSessionTypeType3Type1(str, Enum):
    REAUTH = "reauth"
    VERIFICATION = "verification"

    def __str__(self) -> str:
        return str(self.value)
