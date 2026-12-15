from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.session_status import SessionStatus
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import cast, Union
from typing import Union
from uuid import UUID
import datetime

if TYPE_CHECKING:
    from ..models.session_reference import SessionReference
    from ..models.session_link_sent import SessionLinkSent


T = TypeVar("T", bound="Session")


@_attrs_define
class Session:
    """
    Attributes:
        session_id (UUID):
        verification_id (str):
        status (SessionStatus):
        created_at (datetime.datetime):
        session_token (str): Grants the person's browser access to this session.
        url (Union[None, Unset, str]): The hosted verification link.
        sandbox_scenario (Union[Unset, str]): Echoed when the session was finished by a scenario.
        link_sent (Union[Unset, SessionLinkSent]): Present when send_link was requested, including on reused sessions.
            queued means durably accepted for background delivery, not sent or delivered; cooldown means a pending job, the
            30-second resend interval, or the five-per-hour limit prevents another send.
        reference (Union[Unset, SessionReference]): type reauth: whose stored face is the reference.
        reused (Union[Unset, bool]): true when an unfinished session for the same vendor_data and workflow_id was
            returned instead of a new one.
    """

    session_id: UUID
    verification_id: str
    status: SessionStatus
    created_at: datetime.datetime
    session_token: str
    url: Union[None, Unset, str] = UNSET
    sandbox_scenario: Union[Unset, str] = UNSET
    link_sent: Union[Unset, "SessionLinkSent"] = UNSET
    reference: Union[Unset, "SessionReference"] = UNSET
    reused: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.session_reference import SessionReference
        from ..models.session_link_sent import SessionLinkSent

        session_id = str(self.session_id)

        verification_id = self.verification_id

        status = self.status.value

        created_at = self.created_at.isoformat()

        session_token = self.session_token

        url: Union[None, Unset, str]
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        sandbox_scenario = self.sandbox_scenario

        link_sent: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.link_sent, Unset):
            link_sent = self.link_sent.to_dict()

        reference: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.reference, Unset):
            reference = self.reference.to_dict()

        reused = self.reused

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "session_id": session_id,
                "verification_id": verification_id,
                "status": status,
                "created_at": created_at,
                "session_token": session_token,
            }
        )
        if url is not UNSET:
            field_dict["url"] = url
        if sandbox_scenario is not UNSET:
            field_dict["sandbox_scenario"] = sandbox_scenario
        if link_sent is not UNSET:
            field_dict["link_sent"] = link_sent
        if reference is not UNSET:
            field_dict["reference"] = reference
        if reused is not UNSET:
            field_dict["reused"] = reused

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.session_reference import SessionReference
        from ..models.session_link_sent import SessionLinkSent

        d = dict(src_dict)
        session_id = UUID(d.pop("session_id"))

        verification_id = d.pop("verification_id")

        status = SessionStatus(d.pop("status"))

        created_at = isoparse(d.pop("created_at"))

        session_token = d.pop("session_token")

        def _parse_url(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        url = _parse_url(d.pop("url", UNSET))

        sandbox_scenario = d.pop("sandbox_scenario", UNSET)

        _link_sent = d.pop("link_sent", UNSET)
        link_sent: Union[Unset, SessionLinkSent]
        if isinstance(_link_sent, Unset):
            link_sent = UNSET
        else:
            link_sent = SessionLinkSent.from_dict(_link_sent)

        _reference = d.pop("reference", UNSET)
        reference: Union[Unset, SessionReference]
        if isinstance(_reference, Unset):
            reference = UNSET
        else:
            reference = SessionReference.from_dict(_reference)

        reused = d.pop("reused", UNSET)

        session = cls(
            session_id=session_id,
            verification_id=verification_id,
            status=status,
            created_at=created_at,
            session_token=session_token,
            url=url,
            sandbox_scenario=sandbox_scenario,
            link_sent=link_sent,
            reference=reference,
            reused=reused,
        )

        session.additional_properties = d
        return session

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
