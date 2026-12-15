from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.workflow_catalog_steps_item_billed import WorkflowCatalogStepsItemBilled
from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
    from ..models.workflow_catalog_steps_item_options_item import (
        WorkflowCatalogStepsItemOptionsItem,
    )


T = TypeVar("T", bound="WorkflowCatalogStepsItem")


@_attrs_define
class WorkflowCatalogStepsItem:
    """
    Attributes:
        id (Union[Unset, str]):
        name (Union[Unset, str]):
        description (Union[Unset, str]):
        price_chf (Union[Unset, float]):
        billed (Union[Unset, WorkflowCatalogStepsItemBilled]):
        requires (Union[Unset, list[str]]):
        requires_one_of (Union[Unset, list[list[str]]]):
        options (Union[Unset, list['WorkflowCatalogStepsItemOptionsItem']]):
    """

    id: Union[Unset, str] = UNSET
    name: Union[Unset, str] = UNSET
    description: Union[Unset, str] = UNSET
    price_chf: Union[Unset, float] = UNSET
    billed: Union[Unset, WorkflowCatalogStepsItemBilled] = UNSET
    requires: Union[Unset, list[str]] = UNSET
    requires_one_of: Union[Unset, list[list[str]]] = UNSET
    options: Union[Unset, list["WorkflowCatalogStepsItemOptionsItem"]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.workflow_catalog_steps_item_options_item import (
            WorkflowCatalogStepsItemOptionsItem,
        )

        id = self.id

        name = self.name

        description = self.description

        price_chf = self.price_chf

        billed: Union[Unset, str] = UNSET
        if not isinstance(self.billed, Unset):
            billed = self.billed.value

        requires: Union[Unset, list[str]] = UNSET
        if not isinstance(self.requires, Unset):
            requires = self.requires

        requires_one_of: Union[Unset, list[list[str]]] = UNSET
        if not isinstance(self.requires_one_of, Unset):
            requires_one_of = []
            for requires_one_of_item_data in self.requires_one_of:
                requires_one_of_item = requires_one_of_item_data

                requires_one_of.append(requires_one_of_item)

        options: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.options, Unset):
            options = []
            for options_item_data in self.options:
                options_item = options_item_data.to_dict()
                options.append(options_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if price_chf is not UNSET:
            field_dict["price_chf"] = price_chf
        if billed is not UNSET:
            field_dict["billed"] = billed
        if requires is not UNSET:
            field_dict["requires"] = requires
        if requires_one_of is not UNSET:
            field_dict["requires_one_of"] = requires_one_of
        if options is not UNSET:
            field_dict["options"] = options

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workflow_catalog_steps_item_options_item import (
            WorkflowCatalogStepsItemOptionsItem,
        )

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        price_chf = d.pop("price_chf", UNSET)

        _billed = d.pop("billed", UNSET)
        billed: Union[Unset, WorkflowCatalogStepsItemBilled]
        if isinstance(_billed, Unset):
            billed = UNSET
        else:
            billed = WorkflowCatalogStepsItemBilled(_billed)

        requires = cast(list[str], d.pop("requires", UNSET))

        requires_one_of = []
        _requires_one_of = d.pop("requires_one_of", UNSET)
        for requires_one_of_item_data in _requires_one_of or []:
            requires_one_of_item = cast(list[str], requires_one_of_item_data)

            requires_one_of.append(requires_one_of_item)

        options = []
        _options = d.pop("options", UNSET)
        for options_item_data in _options or []:
            options_item = WorkflowCatalogStepsItemOptionsItem.from_dict(
                options_item_data
            )

            options.append(options_item)

        workflow_catalog_steps_item = cls(
            id=id,
            name=name,
            description=description,
            price_chf=price_chf,
            billed=billed,
            requires=requires,
            requires_one_of=requires_one_of,
            options=options,
        )

        workflow_catalog_steps_item.additional_properties = d
        return workflow_catalog_steps_item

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
