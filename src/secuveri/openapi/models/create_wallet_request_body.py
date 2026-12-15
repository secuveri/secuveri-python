from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="CreateWalletRequestBody")


@_attrs_define
class CreateWalletRequestBody:
    """
    Attributes:
        scope (str):  Example: org.acme.onboarding.
    """

    scope: str

    def to_dict(self) -> dict[str, Any]:
        scope = self.scope

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "scope": scope,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        scope = d.pop("scope")

        create_wallet_request_body = cls(
            scope=scope,
        )

        return create_wallet_request_body
