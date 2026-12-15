from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
    from ..models.list_workflows_response_200_workflows_item import (
        ListWorkflowsResponse200WorkflowsItem,
    )


T = TypeVar("T", bound="ListWorkflowsResponse200")


@_attrs_define
class ListWorkflowsResponse200:
    """
    Attributes:
        workflows (Union[Unset, list['ListWorkflowsResponse200WorkflowsItem']]):
    """

    workflows: Union[Unset, list["ListWorkflowsResponse200WorkflowsItem"]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_workflows_response_200_workflows_item import (
            ListWorkflowsResponse200WorkflowsItem,
        )

        workflows: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.workflows, Unset):
            workflows = []
            for workflows_item_data in self.workflows:
                workflows_item = workflows_item_data.to_dict()
                workflows.append(workflows_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if workflows is not UNSET:
            field_dict["workflows"] = workflows

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_workflows_response_200_workflows_item import (
            ListWorkflowsResponse200WorkflowsItem,
        )

        d = dict(src_dict)
        workflows = []
        _workflows = d.pop("workflows", UNSET)
        for workflows_item_data in _workflows or []:
            workflows_item = ListWorkflowsResponse200WorkflowsItem.from_dict(
                workflows_item_data
            )

            workflows.append(workflows_item)

        list_workflows_response_200 = cls(
            workflows=workflows,
        )

        list_workflows_response_200.additional_properties = d
        return list_workflows_response_200

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
