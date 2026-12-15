from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
    from ..models.finma_record import FinmaRecord


T = TypeVar("T", bound="GetFinmaRecordResponse200")


@_attrs_define
class GetFinmaRecordResponse200:
    """
    Attributes:
        record (FinmaRecord): The FINMA Circular 2016/7 identification record of one verification. Outcomes: MET,
            NOT_MET, REVIEW, NOT_APPLICABLE, NOT_SUPPORTED, INFORMATION.
        signature (Union[None, Unset, str]): Compact JWS; payload is { iss, aud, record }.
    """

    record: "FinmaRecord"
    signature: Union[None, Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.finma_record import FinmaRecord

        record = self.record.to_dict()

        signature: Union[None, Unset, str]
        if isinstance(self.signature, Unset):
            signature = UNSET
        else:
            signature = self.signature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "record": record,
            }
        )
        if signature is not UNSET:
            field_dict["signature"] = signature

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.finma_record import FinmaRecord

        d = dict(src_dict)
        record = FinmaRecord.from_dict(d.pop("record"))

        def _parse_signature(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        signature = _parse_signature(d.pop("signature", UNSET))

        get_finma_record_response_200 = cls(
            record=record,
            signature=signature,
        )

        get_finma_record_response_200.additional_properties = d
        return get_finma_record_response_200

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
