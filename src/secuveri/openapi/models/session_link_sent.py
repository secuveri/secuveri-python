from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.session_link_sent_channel import SessionLinkSentChannel
from ..models.session_link_sent_status import SessionLinkSentStatus
from ..types import UNSET, Unset
from typing import Union


T = TypeVar("T", bound="SessionLinkSent")


@_attrs_define
class SessionLinkSent:
    """Present when send_link was requested, including on reused sessions. queued means durably accepted for background
    delivery, not sent or delivered; cooldown means a pending job, the 30-second resend interval, or the five-per-hour
    limit prevents another send.

        Attributes:
            channel (Union[Unset, SessionLinkSentChannel]):
            status (Union[Unset, SessionLinkSentStatus]):
    """

    channel: Union[Unset, SessionLinkSentChannel] = UNSET
    status: Union[Unset, SessionLinkSentStatus] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel: Union[Unset, str] = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.value

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if channel is not UNSET:
            field_dict["channel"] = channel
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _channel = d.pop("channel", UNSET)
        channel: Union[Unset, SessionLinkSentChannel]
        if isinstance(_channel, Unset):
            channel = UNSET
        else:
            channel = SessionLinkSentChannel(_channel)

        _status = d.pop("status", UNSET)
        status: Union[Unset, SessionLinkSentStatus]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = SessionLinkSentStatus(_status)

        session_link_sent = cls(
            channel=channel,
            status=status,
        )

        session_link_sent.additional_properties = d
        return session_link_sent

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
