from enum import Enum


class CreateSessionLanguageType2Type1(str, Enum):
    DE = "de"
    EL = "el"
    EN = "en"
    ES = "es"
    ES_MX = "es-MX"
    FR = "fr"
    HR = "hr"
    IT = "it"
    JA = "ja"
    NB = "nb"
    NL = "nl"
    PL = "pl"
    PT = "pt"
    SQ = "sq"
    SV = "sv"
    TR = "tr"
    ZH = "zh"

    def __str__(self) -> str:
        return str(self.value)
