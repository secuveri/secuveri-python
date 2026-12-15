from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import Literal, Union, cast
from typing import Union


T = TypeVar("T", bound="JwksKeysItem")


@_attrs_define
class JwksKeysItem:
    """
    Attributes:
        kty (Union[Literal['EC'], Unset]):
        crv (Union[Literal['P-256'], Unset]):
        x (Union[Unset, str]):
        y (Union[Unset, str]):
        kid (Union[Unset, str]):
        use (Union[Literal['sig'], Unset]):
        alg (Union[Literal['ES256'], Unset]):
    """

    kty: Union[Literal["EC"], Unset] = UNSET
    crv: Union[Literal["P-256"], Unset] = UNSET
    x: Union[Unset, str] = UNSET
    y: Union[Unset, str] = UNSET
    kid: Union[Unset, str] = UNSET
    use: Union[Literal["sig"], Unset] = UNSET
    alg: Union[Literal["ES256"], Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kty = self.kty

        crv = self.crv

        x = self.x

        y = self.y

        kid = self.kid

        use = self.use

        alg = self.alg

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kty is not UNSET:
            field_dict["kty"] = kty
        if crv is not UNSET:
            field_dict["crv"] = crv
        if x is not UNSET:
            field_dict["x"] = x
        if y is not UNSET:
            field_dict["y"] = y
        if kid is not UNSET:
            field_dict["kid"] = kid
        if use is not UNSET:
            field_dict["use"] = use
        if alg is not UNSET:
            field_dict["alg"] = alg

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kty = cast(Union[Literal["EC"], Unset], d.pop("kty", UNSET))
        if kty != "EC" and not isinstance(kty, Unset):
            raise ValueError(f"kty must match const 'EC', got '{kty}'")

        crv = cast(Union[Literal["P-256"], Unset], d.pop("crv", UNSET))
        if crv != "P-256" and not isinstance(crv, Unset):
            raise ValueError(f"crv must match const 'P-256', got '{crv}'")

        x = d.pop("x", UNSET)

        y = d.pop("y", UNSET)

        kid = d.pop("kid", UNSET)

        use = cast(Union[Literal["sig"], Unset], d.pop("use", UNSET))
        if use != "sig" and not isinstance(use, Unset):
            raise ValueError(f"use must match const 'sig', got '{use}'")

        alg = cast(Union[Literal["ES256"], Unset], d.pop("alg", UNSET))
        if alg != "ES256" and not isinstance(alg, Unset):
            raise ValueError(f"alg must match const 'ES256', got '{alg}'")

        jwks_keys_item = cls(
            kty=kty,
            crv=crv,
            x=x,
            y=y,
            kid=kid,
            use=use,
            alg=alg,
        )

        jwks_keys_item.additional_properties = d
        return jwks_keys_item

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
