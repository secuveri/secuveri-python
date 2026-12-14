from enum import Enum


class ListWorkflowsStatus(str, Enum):
    ALL = "all"
    DRAFT = "draft"
    PUBLISHED = "published"

    def __str__(self) -> str:
        return str(self.value)
