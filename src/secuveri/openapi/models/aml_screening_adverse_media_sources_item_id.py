from enum import Enum


class AmlScreeningAdverseMediaSourcesItemId(str, Enum):
    BAFIN = "bafin"
    ESMA = "esma"
    FINMA_WARNINGS = "finma_warnings"
    NEWS = "news"
    NEWS_ARCHIVE = "news_archive"
    US_DOJ = "us_doj"
    US_SEC = "us_sec"
    WIKIDATA = "wikidata"

    def __str__(self) -> str:
        return str(self.value)
