from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.result_payload_verification_beneficial_owner_confirmation_channel_type_1 import (
    ResultPayloadVerificationBeneficialOwnerConfirmationChannelType1,
)
from ..models.result_payload_verification_beneficial_owner_confirmation_channel_type_2_type_1 import (
    ResultPayloadVerificationBeneficialOwnerConfirmationChannelType2Type1,
)
from ..models.result_payload_verification_beneficial_owner_confirmation_channel_type_3_type_1 import (
    ResultPayloadVerificationBeneficialOwnerConfirmationChannelType3Type1,
)
from ..models.result_payload_verification_beneficial_owner_confirmation_method_type_1 import (
    ResultPayloadVerificationBeneficialOwnerConfirmationMethodType1,
)
from ..models.result_payload_verification_beneficial_owner_confirmation_method_type_2_type_1 import (
    ResultPayloadVerificationBeneficialOwnerConfirmationMethodType2Type1,
)
from ..models.result_payload_verification_beneficial_owner_confirmation_method_type_3_type_1 import (
    ResultPayloadVerificationBeneficialOwnerConfirmationMethodType3Type1,
)
from ..models.result_payload_verification_beneficial_owner_state import (
    ResultPayloadVerificationBeneficialOwnerState,
)
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import cast, Union
from typing import Union
import datetime


T = TypeVar("T", bound="ResultPayloadVerificationBeneficialOwner")


@_attrs_define
class ResultPayloadVerificationBeneficialOwner:
    """Present when the workflow has the beneficial owner declaration step (FINMA Circular 2016/7 Rz 48). The beneficial
    owner's own details are in the FINMA record and the dashboard, not here.

        Attributes:
            state (Union[Unset, ResultPayloadVerificationBeneficialOwnerState]):
            is_beneficial_owner (Union[None, Unset, bool]): false: the person declared someone else.
            confirmed_at (Union[None, Unset, datetime.datetime]):
            confirmation_method (Union[None, ResultPayloadVerificationBeneficialOwnerConfirmationMethodType1,
                ResultPayloadVerificationBeneficialOwnerConfirmationMethodType2Type1,
                ResultPayloadVerificationBeneficialOwnerConfirmationMethodType3Type1, Unset]):
            confirmation_channel (Union[None, ResultPayloadVerificationBeneficialOwnerConfirmationChannelType1,
                ResultPayloadVerificationBeneficialOwnerConfirmationChannelType2Type1,
                ResultPayloadVerificationBeneficialOwnerConfirmationChannelType3Type1, Unset]):
    """

    state: Union[Unset, ResultPayloadVerificationBeneficialOwnerState] = UNSET
    is_beneficial_owner: Union[None, Unset, bool] = UNSET
    confirmed_at: Union[None, Unset, datetime.datetime] = UNSET
    confirmation_method: Union[
        None,
        ResultPayloadVerificationBeneficialOwnerConfirmationMethodType1,
        ResultPayloadVerificationBeneficialOwnerConfirmationMethodType2Type1,
        ResultPayloadVerificationBeneficialOwnerConfirmationMethodType3Type1,
        Unset,
    ] = UNSET
    confirmation_channel: Union[
        None,
        ResultPayloadVerificationBeneficialOwnerConfirmationChannelType1,
        ResultPayloadVerificationBeneficialOwnerConfirmationChannelType2Type1,
        ResultPayloadVerificationBeneficialOwnerConfirmationChannelType3Type1,
        Unset,
    ] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        state: Union[Unset, str] = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        is_beneficial_owner: Union[None, Unset, bool]
        if isinstance(self.is_beneficial_owner, Unset):
            is_beneficial_owner = UNSET
        else:
            is_beneficial_owner = self.is_beneficial_owner

        confirmed_at: Union[None, Unset, str]
        if isinstance(self.confirmed_at, Unset):
            confirmed_at = UNSET
        elif isinstance(self.confirmed_at, datetime.datetime):
            confirmed_at = self.confirmed_at.isoformat()
        else:
            confirmed_at = self.confirmed_at

        confirmation_method: Union[None, Unset, str]
        if isinstance(self.confirmation_method, Unset):
            confirmation_method = UNSET
        elif isinstance(
            self.confirmation_method,
            ResultPayloadVerificationBeneficialOwnerConfirmationMethodType1,
        ):
            confirmation_method = self.confirmation_method.value
        elif isinstance(
            self.confirmation_method,
            ResultPayloadVerificationBeneficialOwnerConfirmationMethodType2Type1,
        ):
            confirmation_method = self.confirmation_method.value
        elif isinstance(
            self.confirmation_method,
            ResultPayloadVerificationBeneficialOwnerConfirmationMethodType3Type1,
        ):
            confirmation_method = self.confirmation_method.value
        else:
            confirmation_method = self.confirmation_method

        confirmation_channel: Union[None, Unset, str]
        if isinstance(self.confirmation_channel, Unset):
            confirmation_channel = UNSET
        elif isinstance(
            self.confirmation_channel,
            ResultPayloadVerificationBeneficialOwnerConfirmationChannelType1,
        ):
            confirmation_channel = self.confirmation_channel.value
        elif isinstance(
            self.confirmation_channel,
            ResultPayloadVerificationBeneficialOwnerConfirmationChannelType2Type1,
        ):
            confirmation_channel = self.confirmation_channel.value
        elif isinstance(
            self.confirmation_channel,
            ResultPayloadVerificationBeneficialOwnerConfirmationChannelType3Type1,
        ):
            confirmation_channel = self.confirmation_channel.value
        else:
            confirmation_channel = self.confirmation_channel

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if state is not UNSET:
            field_dict["state"] = state
        if is_beneficial_owner is not UNSET:
            field_dict["is_beneficial_owner"] = is_beneficial_owner
        if confirmed_at is not UNSET:
            field_dict["confirmed_at"] = confirmed_at
        if confirmation_method is not UNSET:
            field_dict["confirmation_method"] = confirmation_method
        if confirmation_channel is not UNSET:
            field_dict["confirmation_channel"] = confirmation_channel

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _state = d.pop("state", UNSET)
        state: Union[Unset, ResultPayloadVerificationBeneficialOwnerState]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = ResultPayloadVerificationBeneficialOwnerState(_state)

        def _parse_is_beneficial_owner(data: object) -> Union[None, Unset, bool]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, bool], data)

        is_beneficial_owner = _parse_is_beneficial_owner(
            d.pop("is_beneficial_owner", UNSET)
        )

        def _parse_confirmed_at(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                confirmed_at_type_0 = isoparse(data)

                return confirmed_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        confirmed_at = _parse_confirmed_at(d.pop("confirmed_at", UNSET))

        def _parse_confirmation_method(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationBeneficialOwnerConfirmationMethodType1,
            ResultPayloadVerificationBeneficialOwnerConfirmationMethodType2Type1,
            ResultPayloadVerificationBeneficialOwnerConfirmationMethodType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                confirmation_method_type_1 = (
                    ResultPayloadVerificationBeneficialOwnerConfirmationMethodType1(
                        data
                    )
                )

                return confirmation_method_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                confirmation_method_type_2_type_1 = ResultPayloadVerificationBeneficialOwnerConfirmationMethodType2Type1(
                    data
                )

                return confirmation_method_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                confirmation_method_type_3_type_1 = ResultPayloadVerificationBeneficialOwnerConfirmationMethodType3Type1(
                    data
                )

                return confirmation_method_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationBeneficialOwnerConfirmationMethodType1,
                    ResultPayloadVerificationBeneficialOwnerConfirmationMethodType2Type1,
                    ResultPayloadVerificationBeneficialOwnerConfirmationMethodType3Type1,
                    Unset,
                ],
                data,
            )

        confirmation_method = _parse_confirmation_method(
            d.pop("confirmation_method", UNSET)
        )

        def _parse_confirmation_channel(
            data: object,
        ) -> Union[
            None,
            ResultPayloadVerificationBeneficialOwnerConfirmationChannelType1,
            ResultPayloadVerificationBeneficialOwnerConfirmationChannelType2Type1,
            ResultPayloadVerificationBeneficialOwnerConfirmationChannelType3Type1,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                confirmation_channel_type_1 = (
                    ResultPayloadVerificationBeneficialOwnerConfirmationChannelType1(
                        data
                    )
                )

                return confirmation_channel_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                confirmation_channel_type_2_type_1 = ResultPayloadVerificationBeneficialOwnerConfirmationChannelType2Type1(
                    data
                )

                return confirmation_channel_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                confirmation_channel_type_3_type_1 = ResultPayloadVerificationBeneficialOwnerConfirmationChannelType3Type1(
                    data
                )

                return confirmation_channel_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    None,
                    ResultPayloadVerificationBeneficialOwnerConfirmationChannelType1,
                    ResultPayloadVerificationBeneficialOwnerConfirmationChannelType2Type1,
                    ResultPayloadVerificationBeneficialOwnerConfirmationChannelType3Type1,
                    Unset,
                ],
                data,
            )

        confirmation_channel = _parse_confirmation_channel(
            d.pop("confirmation_channel", UNSET)
        )

        result_payload_verification_beneficial_owner = cls(
            state=state,
            is_beneficial_owner=is_beneficial_owner,
            confirmed_at=confirmed_at,
            confirmation_method=confirmation_method,
            confirmation_channel=confirmation_channel,
        )

        result_payload_verification_beneficial_owner.additional_properties = d
        return result_payload_verification_beneficial_owner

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
