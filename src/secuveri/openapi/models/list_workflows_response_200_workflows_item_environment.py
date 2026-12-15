from enum import Enum


class ListWorkflowsResponse200WorkflowsItemEnvironment(str, Enum):
    PRODUCTION = "production"
    SANDBOX = "sandbox"

    def __str__(self) -> str:
        return str(self.value)
