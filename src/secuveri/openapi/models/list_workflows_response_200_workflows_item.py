from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.list_workflows_response_200_workflows_item_environment import (
    ListWorkflowsResponse200WorkflowsItemEnvironment,
)
from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union
from uuid import UUID


T = TypeVar("T", bound="ListWorkflowsResponse200WorkflowsItem")


@_attrs_define
class ListWorkflowsResponse200WorkflowsItem:
    """
    Attributes:
        id (Union[Unset, UUID]):
        name (Union[Unset, str]):
        environment (Union[Unset, ListWorkflowsResponse200WorkflowsItemEnvironment]):
        minimum_age (Union[None, Unset, int]):
        steps (Union[Unset, list[str]]):
    """

    id: Union[Unset, UUID] = UNSET
    name: Union[Unset, str] = UNSET
    environment: Union[Unset, ListWorkflowsResponse200WorkflowsItemEnvironment] = UNSET
    minimum_age: Union[None, Unset, int] = UNSET
    steps: Union[Unset, list[str]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: Union[Unset, str] = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name = self.name

        environment: Union[Unset, str] = UNSET
        if not isinstance(self.environment, Unset):
            environment = self.environment.value

        minimum_age: Union[None, Unset, int]
        if isinstance(self.minimum_age, Unset):
            minimum_age = UNSET
        else:
            minimum_age = self.minimum_age

        steps: Union[Unset, list[str]] = UNSET
        if not isinstance(self.steps, Unset):
            steps = self.steps

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if environment is not UNSET:
            field_dict["environment"] = environment
        if minimum_age is not UNSET:
            field_dict["minimum_age"] = minimum_age
        if steps is not UNSET:
            field_dict["steps"] = steps

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: Union[Unset, UUID]
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        name = d.pop("name", UNSET)

        _environment = d.pop("environment", UNSET)
        environment: Union[Unset, ListWorkflowsResponse200WorkflowsItemEnvironment]
        if isinstance(_environment, Unset):
            environment = UNSET
        else:
            environment = ListWorkflowsResponse200WorkflowsItemEnvironment(_environment)

        def _parse_minimum_age(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        minimum_age = _parse_minimum_age(d.pop("minimum_age", UNSET))

        steps = cast(list[str], d.pop("steps", UNSET))

        list_workflows_response_200_workflows_item = cls(
            id=id,
            name=name,
            environment=environment,
            minimum_age=minimum_age,
            steps=steps,
        )

        list_workflows_response_200_workflows_item.additional_properties = d
        return list_workflows_response_200_workflows_item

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
