from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
    from ..models.result_payload_verification import ResultPayloadVerification


T = TypeVar("T", bound="ResultPayload")


@_attrs_define
class ResultPayload:
    """
    Attributes:
        iss (Union[Unset, str]):
        aud (Union[Unset, str]): Your organization id.
        sub (Union[Unset, str]): The verification id.
        iat (Union[Unset, int]):
        jti (Union[Unset, str]):
        verification (Union[Unset, ResultPayloadVerification]):
    """

    iss: Union[Unset, str] = UNSET
    aud: Union[Unset, str] = UNSET
    sub: Union[Unset, str] = UNSET
    iat: Union[Unset, int] = UNSET
    jti: Union[Unset, str] = UNSET
    verification: Union[Unset, "ResultPayloadVerification"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.result_payload_verification import ResultPayloadVerification

        iss = self.iss

        aud = self.aud

        sub = self.sub

        iat = self.iat

        jti = self.jti

        verification: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.verification, Unset):
            verification = self.verification.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if iss is not UNSET:
            field_dict["iss"] = iss
        if aud is not UNSET:
            field_dict["aud"] = aud
        if sub is not UNSET:
            field_dict["sub"] = sub
        if iat is not UNSET:
            field_dict["iat"] = iat
        if jti is not UNSET:
            field_dict["jti"] = jti
        if verification is not UNSET:
            field_dict["verification"] = verification

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.result_payload_verification import ResultPayloadVerification

        d = dict(src_dict)
        iss = d.pop("iss", UNSET)

        aud = d.pop("aud", UNSET)

        sub = d.pop("sub", UNSET)

        iat = d.pop("iat", UNSET)

        jti = d.pop("jti", UNSET)

        _verification = d.pop("verification", UNSET)
        verification: Union[Unset, ResultPayloadVerification]
        if isinstance(_verification, Unset):
            verification = UNSET
        else:
            verification = ResultPayloadVerification.from_dict(_verification)

        result_payload = cls(
            iss=iss,
            aud=aud,
            sub=sub,
            iat=iat,
            jti=jti,
            verification=verification,
        )

        result_payload.additional_properties = d
        return result_payload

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
