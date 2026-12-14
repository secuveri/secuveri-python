from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_session_language_type_1 import CreateSessionLanguageType1
from ..models.create_session_language_type_2_type_1 import (
    CreateSessionLanguageType2Type1,
)
from ..models.create_session_language_type_3_type_1 import (
    CreateSessionLanguageType3Type1,
)
from ..models.create_session_sandbox_scenario_type_1 import (
    CreateSessionSandboxScenarioType1,
)
from ..models.create_session_sandbox_scenario_type_2_type_1 import (
    CreateSessionSandboxScenarioType2Type1,
)
from ..models.create_session_sandbox_scenario_type_3_type_1 import (
    CreateSessionSandboxScenarioType3Type1,
)
from ..models.create_session_send_link_type_1 import CreateSessionSendLinkType1
from ..models.create_session_send_link_type_2_type_1 import (
    CreateSessionSendLinkType2Type1,
)
from ..models.create_session_send_link_type_3_type_1 import (
    CreateSessionSendLinkType3Type1,
)
from ..models.create_session_type_type_1 import CreateSessionTypeType1
from ..models.create_session_type_type_2_type_1 import CreateSessionTypeType2Type1
from ..models.create_session_type_type_3_type_1 import CreateSessionTypeType3Type1
from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
    from ..models.create_session_metadata_type_0 import CreateSessionMetadataType0
    from ..models.create_session_contact_type_0 import CreateSessionContactType0
    from ..models.create_session_expected_details_type_0 import (
        CreateSessionExpectedDetailsType0,
    )
    from ..models.create_session_location_target_type_0 import (
        CreateSessionLocationTargetType0,
    )


T = TypeVar("T", bound="CreateSession")


@_attrs_define
class CreateSession:
    """
    Attributes:
        workflow_id (Union[None, Unset, str]): A published workflow of your organization.
        vendor_data (Union[None, Unset, str]): Your id for the person. Returned in webhooks and results. While a session
            for the same vendor_data and workflow_id is unfinished, creating again returns it.
        metadata (Union['CreateSessionMetadataType0', None, Unset]): Your JSON, up to 16 KB. Returned in webhooks and
            results. Stored as plain JSON: do not put sensitive personal data here.
        callback_url (Union[None, Unset, str]): https URL the person is sent back to at the end.
        language (Union[CreateSessionLanguageType1, CreateSessionLanguageType2Type1, CreateSessionLanguageType3Type1,
            None, Unset]):
        contact (Union['CreateSessionContactType0', None, Unset]): Prefills the email and phone steps of the workflow.
        reusable (Union[None, Unset, bool]): The person may present their secuveri ID (secuveri Wallet) instead of
            capturing a document; a new liveness selfie is matched against its portrait. Needs Liveness Check and Face Match
            in the workflow; not with AML screening, proof of address or age estimation (422). 503 when reusable
            verification is not available.
        type_ (Union[CreateSessionTypeType1, CreateSessionTypeType2Type1, CreateSessionTypeType3Type1, None, Unset]):
            reauth: a selfie with liveness matched against the face of the customer's last approved verification (needs
            vendor_data). 409 no_reference when no stored face remains.
        send_link (Union[CreateSessionSendLinkType1, CreateSessionSendLinkType2Type1, CreateSessionSendLinkType3Type1,
            None, Unset]): Also send the hosted link to contact.email or contact.phone, in the session's language.
            Organization keys only.
        sandbox_scenario (Union[CreateSessionSandboxScenarioType1, CreateSessionSandboxScenarioType2Type1,
            CreateSessionSandboxScenarioType3Type1, None, Unset]): sk_test_ keys only. The session finishes at once with
            this outcome, with the usual webhook and signed result. Free; nothing is captured.
        location_target (Union['CreateSessionLocationTargetType0', None, Unset]): Location check: the place the person
            must be at, such as a delivery address. Needs a workflow with Location Check; required when its Require target
            place option is on. Stored encrypted; the report keeps only the label, radius and distance.
        expected_details (Union['CreateSessionExpectedDetailsType0', None, Unset]): Who you expect. A field that
            disagrees with the document sends the verification to review (EXPECTED_DETAILS_REVIEW). Dates as YYYY-MM-DD,
            countries as ISO alpha-3. The address fields are not on identity documents and are never compared with them: the
            FINMA profile uses them for its digital address evidence (country against the IP country; Swiss postal code and
            locality against the official directory) when no proof of address was read.
        ryzeid_expected_subject (Union[Unset, str]): Require a particular previously bound RyzeID account. Supply the
            subject scoped to your RyzeID tenant. Requires an organization key and a published workflow with RyzeID Palm
            Verification.
    """

    workflow_id: Union[None, Unset, str] = UNSET
    vendor_data: Union[None, Unset, str] = UNSET
    metadata: Union["CreateSessionMetadataType0", None, Unset] = UNSET
    callback_url: Union[None, Unset, str] = UNSET
    language: Union[
        CreateSessionLanguageType1,
        CreateSessionLanguageType2Type1,
        CreateSessionLanguageType3Type1,
        None,
        Unset,
    ] = UNSET
    contact: Union["CreateSessionContactType0", None, Unset] = UNSET
    reusable: Union[None, Unset, bool] = UNSET
    type_: Union[
        CreateSessionTypeType1,
        CreateSessionTypeType2Type1,
        CreateSessionTypeType3Type1,
        None,
        Unset,
    ] = UNSET
    send_link: Union[
        CreateSessionSendLinkType1,
        CreateSessionSendLinkType2Type1,
        CreateSessionSendLinkType3Type1,
        None,
        Unset,
    ] = UNSET
    sandbox_scenario: Union[
        CreateSessionSandboxScenarioType1,
        CreateSessionSandboxScenarioType2Type1,
        CreateSessionSandboxScenarioType3Type1,
        None,
        Unset,
    ] = UNSET
    location_target: Union["CreateSessionLocationTargetType0", None, Unset] = UNSET
    expected_details: Union["CreateSessionExpectedDetailsType0", None, Unset] = UNSET
    ryzeid_expected_subject: Union[Unset, str] = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_session_metadata_type_0 import CreateSessionMetadataType0
        from ..models.create_session_contact_type_0 import CreateSessionContactType0
        from ..models.create_session_expected_details_type_0 import (
            CreateSessionExpectedDetailsType0,
        )
        from ..models.create_session_location_target_type_0 import (
            CreateSessionLocationTargetType0,
        )

        workflow_id: Union[None, Unset, str]
        if isinstance(self.workflow_id, Unset):
            workflow_id = UNSET
        else:
            workflow_id = self.workflow_id

        vendor_data: Union[None, Unset, str]
        if isinstance(self.vendor_data, Unset):
            vendor_data = UNSET
        else:
            vendor_data = self.vendor_data

        metadata: Union[None, Unset, dict[str, Any]]
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, CreateSessionMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        callback_url: Union[None, Unset, str]
        if isinstance(self.callback_url, Unset):
            callback_url = UNSET
        else:
            callback_url = self.callback_url

        language: Union[None, Unset, str]
        if isinstance(self.language, Unset):
            language = UNSET
        elif isinstance(self.language, CreateSessionLanguageType1):
            language = self.language.value
        elif isinstance(self.language, CreateSessionLanguageType2Type1):
            language = self.language.value
        elif isinstance(self.language, CreateSessionLanguageType3Type1):
            language = self.language.value
        else:
            language = self.language

        contact: Union[None, Unset, dict[str, Any]]
        if isinstance(self.contact, Unset):
            contact = UNSET
        elif isinstance(self.contact, CreateSessionContactType0):
            contact = self.contact.to_dict()
        else:
            contact = self.contact

        reusable: Union[None, Unset, bool]
        if isinstance(self.reusable, Unset):
            reusable = UNSET
        else:
            reusable = self.reusable

        type_: Union[None, Unset, str]
        if isinstance(self.type_, Unset):
            type_ = UNSET
        elif isinstance(self.type_, CreateSessionTypeType1):
            type_ = self.type_.value
        elif isinstance(self.type_, CreateSessionTypeType2Type1):
            type_ = self.type_.value
        elif isinstance(self.type_, CreateSessionTypeType3Type1):
            type_ = self.type_.value
        else:
            type_ = self.type_

        send_link: Union[None, Unset, str]
        if isinstance(self.send_link, Unset):
            send_link = UNSET
        elif isinstance(self.send_link, CreateSessionSendLinkType1):
            send_link = self.send_link.value
        elif isinstance(self.send_link, CreateSessionSendLinkType2Type1):
            send_link = self.send_link.value
        elif isinstance(self.send_link, CreateSessionSendLinkType3Type1):
            send_link = self.send_link.value
        else:
            send_link = self.send_link

        sandbox_scenario: Union[None, Unset, str]
        if isinstance(self.sandbox_scenario, Unset):
            sandbox_scenario = UNSET
        elif isinstance(self.sandbox_scenario, CreateSessionSandboxScenarioType1):
            sandbox_scenario = self.sandbox_scenario.value
        elif isinstance(self.sandbox_scenario, CreateSessionSandboxScenarioType2Type1):
            sandbox_scenario = self.sandbox_scenario.value
        elif isinstance(self.sandbox_scenario, CreateSessionSandboxScenarioType3Type1):
            sandbox_scenario = self.sandbox_scenario.value
        else:
            sandbox_scenario = self.sandbox_scenario

        location_target: Union[None, Unset, dict[str, Any]]
        if isinstance(self.location_target, Unset):
            location_target = UNSET
        elif isinstance(self.location_target, CreateSessionLocationTargetType0):
            location_target = self.location_target.to_dict()
        else:
            location_target = self.location_target

        expected_details: Union[None, Unset, dict[str, Any]]
        if isinstance(self.expected_details, Unset):
            expected_details = UNSET
        elif isinstance(self.expected_details, CreateSessionExpectedDetailsType0):
            expected_details = self.expected_details.to_dict()
        else:
            expected_details = self.expected_details

        ryzeid_expected_subject = self.ryzeid_expected_subject

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if workflow_id is not UNSET:
            field_dict["workflow_id"] = workflow_id
        if vendor_data is not UNSET:
            field_dict["vendor_data"] = vendor_data
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if callback_url is not UNSET:
            field_dict["callback_url"] = callback_url
        if language is not UNSET:
            field_dict["language"] = language
        if contact is not UNSET:
            field_dict["contact"] = contact
        if reusable is not UNSET:
            field_dict["reusable"] = reusable
        if type_ is not UNSET:
            field_dict["type"] = type_
        if send_link is not UNSET:
            field_dict["send_link"] = send_link
        if sandbox_scenario is not UNSET:
            field_dict["sandbox_scenario"] = sandbox_scenario
        if location_target is not UNSET:
            field_dict["location_target"] = location_target
        if expected_details is not UNSET:
            field_dict["expected_details"] = expected_details
        if ryzeid_expected_subject is not UNSET:
            field_dict["ryzeid_expected_subject"] = ryzeid_expected_subject

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_session_metadata_type_0 import CreateSessionMetadataType0
        from ..models.create_session_contact_type_0 import CreateSessionContactType0
        from ..models.create_session_expected_details_type_0 import (
            CreateSessionExpectedDetailsType0,
        )
        from ..models.create_session_location_target_type_0 import (
            CreateSessionLocationTargetType0,
        )

        d = dict(src_dict)

        def _parse_workflow_id(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        workflow_id = _parse_workflow_id(d.pop("workflow_id", UNSET))

        def _parse_vendor_data(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        vendor_data = _parse_vendor_data(d.pop("vendor_data", UNSET))

        def _parse_metadata(
            data: object,
        ) -> Union["CreateSessionMetadataType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = CreateSessionMetadataType0.from_dict(data)

                return metadata_type_0
            except:  # noqa: E722
                pass
            return cast(Union["CreateSessionMetadataType0", None, Unset], data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        def _parse_callback_url(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        callback_url = _parse_callback_url(d.pop("callback_url", UNSET))

        def _parse_language(
            data: object,
        ) -> Union[
            CreateSessionLanguageType1,
            CreateSessionLanguageType2Type1,
            CreateSessionLanguageType3Type1,
            None,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                language_type_1 = CreateSessionLanguageType1(data)

                return language_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                language_type_2_type_1 = CreateSessionLanguageType2Type1(data)

                return language_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                language_type_3_type_1 = CreateSessionLanguageType3Type1(data)

                return language_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    CreateSessionLanguageType1,
                    CreateSessionLanguageType2Type1,
                    CreateSessionLanguageType3Type1,
                    None,
                    Unset,
                ],
                data,
            )

        language = _parse_language(d.pop("language", UNSET))

        def _parse_contact(
            data: object,
        ) -> Union["CreateSessionContactType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                contact_type_0 = CreateSessionContactType0.from_dict(data)

                return contact_type_0
            except:  # noqa: E722
                pass
            return cast(Union["CreateSessionContactType0", None, Unset], data)

        contact = _parse_contact(d.pop("contact", UNSET))

        def _parse_reusable(data: object) -> Union[None, Unset, bool]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, bool], data)

        reusable = _parse_reusable(d.pop("reusable", UNSET))

        def _parse_type_(
            data: object,
        ) -> Union[
            CreateSessionTypeType1,
            CreateSessionTypeType2Type1,
            CreateSessionTypeType3Type1,
            None,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_1 = CreateSessionTypeType1(data)

                return type_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_2_type_1 = CreateSessionTypeType2Type1(data)

                return type_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_3_type_1 = CreateSessionTypeType3Type1(data)

                return type_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    CreateSessionTypeType1,
                    CreateSessionTypeType2Type1,
                    CreateSessionTypeType3Type1,
                    None,
                    Unset,
                ],
                data,
            )

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_send_link(
            data: object,
        ) -> Union[
            CreateSessionSendLinkType1,
            CreateSessionSendLinkType2Type1,
            CreateSessionSendLinkType3Type1,
            None,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                send_link_type_1 = CreateSessionSendLinkType1(data)

                return send_link_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                send_link_type_2_type_1 = CreateSessionSendLinkType2Type1(data)

                return send_link_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                send_link_type_3_type_1 = CreateSessionSendLinkType3Type1(data)

                return send_link_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    CreateSessionSendLinkType1,
                    CreateSessionSendLinkType2Type1,
                    CreateSessionSendLinkType3Type1,
                    None,
                    Unset,
                ],
                data,
            )

        send_link = _parse_send_link(d.pop("send_link", UNSET))

        def _parse_sandbox_scenario(
            data: object,
        ) -> Union[
            CreateSessionSandboxScenarioType1,
            CreateSessionSandboxScenarioType2Type1,
            CreateSessionSandboxScenarioType3Type1,
            None,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sandbox_scenario_type_1 = CreateSessionSandboxScenarioType1(data)

                return sandbox_scenario_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sandbox_scenario_type_2_type_1 = CreateSessionSandboxScenarioType2Type1(
                    data
                )

                return sandbox_scenario_type_2_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sandbox_scenario_type_3_type_1 = CreateSessionSandboxScenarioType3Type1(
                    data
                )

                return sandbox_scenario_type_3_type_1
            except:  # noqa: E722
                pass
            return cast(
                Union[
                    CreateSessionSandboxScenarioType1,
                    CreateSessionSandboxScenarioType2Type1,
                    CreateSessionSandboxScenarioType3Type1,
                    None,
                    Unset,
                ],
                data,
            )

        sandbox_scenario = _parse_sandbox_scenario(d.pop("sandbox_scenario", UNSET))

        def _parse_location_target(
            data: object,
        ) -> Union["CreateSessionLocationTargetType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                location_target_type_0 = CreateSessionLocationTargetType0.from_dict(
                    data
                )

                return location_target_type_0
            except:  # noqa: E722
                pass
            return cast(Union["CreateSessionLocationTargetType0", None, Unset], data)

        location_target = _parse_location_target(d.pop("location_target", UNSET))

        def _parse_expected_details(
            data: object,
        ) -> Union["CreateSessionExpectedDetailsType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                expected_details_type_0 = CreateSessionExpectedDetailsType0.from_dict(
                    data
                )

                return expected_details_type_0
            except:  # noqa: E722
                pass
            return cast(Union["CreateSessionExpectedDetailsType0", None, Unset], data)

        expected_details = _parse_expected_details(d.pop("expected_details", UNSET))

        ryzeid_expected_subject = d.pop("ryzeid_expected_subject", UNSET)

        create_session = cls(
            workflow_id=workflow_id,
            vendor_data=vendor_data,
            metadata=metadata,
            callback_url=callback_url,
            language=language,
            contact=contact,
            reusable=reusable,
            type_=type_,
            send_link=send_link,
            sandbox_scenario=sandbox_scenario,
            location_target=location_target,
            expected_details=expected_details,
            ryzeid_expected_subject=ryzeid_expected_subject,
        )

        return create_session
