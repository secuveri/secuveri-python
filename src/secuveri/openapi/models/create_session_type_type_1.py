from enum import Enum


class CreateSessionTypeType1(str, Enum):
    REAUTH = "reauth"
    VERIFICATION = "verification"

    def __str__(self) -> str:
        return str(self.value)
