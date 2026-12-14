from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.result_payload_verification_finma_address_method_type_1 import (
    ResultPayloadVerificationFinmaAddressMethodType1,
)
from ..models.result_payload_verification_finma_address_method_type_2_type_1 import (
    ResultPayloadVerificationFinmaAddressMethodType2Type1,
)
from ..models.result_payload_verification_finma_address_method_type_3_type_1 import (
    ResultPayloadVerificationFinmaAddressMethodType3Type1,
)
from ..models.result_payload_verification_finma_profile import (
    ResultPayloadVerificationFinmaProfile,
)
from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
    from ..models.result_payload_verification_finma_security_features_type_0 import (
        ResultPayloadVerificationFinmaSecurityFeaturesType0,
    )


T = TypeVar("T", bound="ResultPayloadVerificationFinma")


@_attrs_define
class ResultPayloadVerificationFinma:
    """Present for workflows with the FINMA online identification profile.

    Attributes:
        profile (Union[Unset, ResultPayloadVerificationFinmaProfile]):
        reasons (Union[Unset, list[str]]): The profile's holds (also listed under outcome_reason codes).
        security_features (Union['ResultPayloadVerificationFinmaSecurityFeaturesType0', None, Unset]):
        address_method (Union[None, ResultPayloadVerificationFinmaAddressMethodType1,
            ResultPayloadVerificationFinmaAddressMethodType2Type1, ResultPayloadVerificationFinmaAddressMethodType3Type1,
            Unset]):
        second_reviewer_required (Union[Unset, bool]):
    """

    profile: Union[Unset, ResultPayloadVerificationFinmaProfile] = UNSET
    reasons: Union[Unset, list[str]] = UNSET
    security_features: Union[
        "ResultPayloadVerificationFinmaSecurityFeaturesType0", None, Unset
    ] = UNSET
    address_method: Union[
        None,
        ResultPayloadVerificationFinmaAddressMethodType1,
        ResultPayloadVerificationFinmaAddressMethodType2Type1,
        ResultPayloadVerificationFinmaAddressMethodType3Type1,
        Unset,
    ] = UNSET
    second_reviewer_required: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.result_payload_verification_finma_security_features_type_0 import (
            ResultPayloadVerificationFinmaSecurityFeaturesType0,
        )

        profile: Union[Unset, str] = UNSET
        if not isinstance(self.profile, Unset):
            profile = self.profile.value

        reasons: Union[Unset, list[str]] = UNSET
        if not isinstance(self.reasons, Unset):
            reasons = self.reasons

        security_features: Union[None, Unset, dict[str, Any]]
        if isinstance(self.security_features, Unset):
            security_features = UNSET
        elif isinstance(
            self.security_features, ResultPayloadVerificationFinmaSecurityFeaturesType0
        ):
            security_features = self.security_features.to_dict()
        else:
            security_features = self.security_features

        address_method: Union[None, Unset, str]
        if isinstance(self.address_method, Unset):
            address_method = UNSET
        elif isinstance(
            self.address_method, ResultPayloadVerificationFinmaAddressMethodType1
        ):
            address_method = self.address_method.value
        elif isinstance(
            self.address_method, ResultPayloadVerificationFinmaAddressMethodType2Type1
        ):
            address_method = self.address_method.value
        elif isinstance(
            self.address_method, ResultPayloadVerificationFinmaAddressMethodType3Type1
        ):
            address_method = self.address_method.value
        else:
            address_method = self.address_method

        second_reviewer_required = self.second_reviewer_required

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if profile is not UNSET:
            field_dict["profile"] = profile
        if reasons is not UNSET:
            field_dict["reasons"] = reasons
        if security_features is not UNSET:
            field_dict["security_features"] = security_features
        if address_method is not UNSET:
            field_dict["address_method"] = address_method
        if second_reviewer_required is not UNSET:
            field_dict["second_reviewer_required"] = second_reviewer_required

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.result_payload_verification_finma_security_features_type_0 import (
            ResultPayloadVerificationFinmaSecurityFeaturesType0,
        )

        d = dict(src_dict)
        _profile = d.pop("profile", UNSET)
        profile: Union[Unset, ResultPayloadVerificationFinmaProfile]
        if isinstance(_profile, Unset):
            profile = UNSET
        else:
            profile = ResultPayloadVerificationFinmaProfile(_profile)

        reasons = cast(list[str], d.pop("reasons", UNSET))

        def _parse_security_features(
            data: object,
        ) -> Union["ResultPayloadVerificationFinmaSecurityFeaturesType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                security_features_type_0 = (
                    ResultPayloadVerificationFinmaSecurityFeaturesType0.from_dict(data)
                )

                return security_features_type_0
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    "ResultPayloadVerificationFinmaSecurityFeaturesType0", None, Unset
                ],
                data,
            )

        security_features = _parse_security_features(d.pop("security_features", UNSET))

        def _parse_address_method(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationFinmaAddressMethodType1,
            ResultPayloadVerificationFinmaAddressMethodType2Type1,
            ResultPayloadVerificationFinmaAddressMethodType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                address_method_type_1 = (
                    ResultPayloadVerificationFinmaAddressMethodType1(data)
                )

                return address_method_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                address_method_type_2_type_1 = (
                    ResultPayloadVerificationFinmaAddressMethodType2Type1(data)
                )

                return address_method_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                address_method_type_3_type_1 = (
                    ResultPayloadVerificationFinmaAddressMethodType3Type1(data)
                )

                return address_method_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationFinmaAddressMethodType1,
                    ResultPayloadVerificationFinmaAddressMethodType2Type1,
                    ResultPayloadVerificationFinmaAddressMethodType3Type1,
                    Unset,
                ],
                data,
            )

        address_method = _parse_address_method(d.pop("address_method", UNSET))

        second_reviewer_required = d.pop("second_reviewer_required", UNSET)

        result_payload_verification_finma = cls(
            profile=profile,
            reasons=reasons,
            security_features=security_features,
            address_method=address_method,
            second_reviewer_required=second_reviewer_required,
        )

        result_payload_verification_finma.additional_properties = d
        return result_payload_verification_finma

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
