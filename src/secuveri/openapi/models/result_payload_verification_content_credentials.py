from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
    from ..models.result_payload_verification_content_credentials_images_item import (
        ResultPayloadVerificationContentCredentialsImagesItem,
    )


T = TypeVar("T", bound="ResultPayloadVerificationContentCredentials")


@_attrs_define
class ResultPayloadVerificationContentCredentials:
    """Present when the workflow checks Content Credentials (C2PA) (identity-document option, or the proof-of-address
    option of older workflows). One entry per checked image: the document photos and the uploaded proof of address.

        Attributes:
            images (Union[Unset, list['ResultPayloadVerificationContentCredentialsImagesItem']]):
    """

    images: Union[
        Unset, list["ResultPayloadVerificationContentCredentialsImagesItem"]
    ] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.result_payload_verification_content_credentials_images_item import (
            ResultPayloadVerificationContentCredentialsImagesItem,
        )

        images: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.images, Unset):
            images = []
            for images_item_data in self.images:
                images_item = images_item_data.to_dict()
                images.append(images_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if images is not UNSET:
            field_dict["images"] = images

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.result_payload_verification_content_credentials_images_item import (
            ResultPayloadVerificationContentCredentialsImagesItem,
        )

        d = dict(src_dict)
        images = []
        _images = d.pop("images", UNSET)
        for images_item_data in _images or []:
            images_item = (
                ResultPayloadVerificationContentCredentialsImagesItem.from_dict(
                    images_item_data
                )
            )

            images.append(images_item)

        result_payload_verification_content_credentials = cls(
            images=images,
        )

        result_payload_verification_content_credentials.additional_properties = d
        return result_payload_verification_content_credentials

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
