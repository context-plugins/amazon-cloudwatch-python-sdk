from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type import ResourceTypeOrStr
from .link_configuration import LinkConfiguration, LinkConfigurationDict


class CreateLinkRequest(SdkBaseModel):
    label_template: str = Field(alias="LabelTemplate")
    """Specify a friendly human-readable name to use to identify this source account when you are viewing data from it
    in the monitoring account. You can use a custom label or use the following variables: $AccountName is the name of
    the account $AccountEmail is the globally unique email address of the account $AccountEmailNoDomain is the email
    address of the account without the domain name In the Amazon Web Services GovCloud (US-East) and Amazon Web Services
    GovCloud (US-West) Regions, the only supported option is to use custom labels, and the $AccountName, $AccountEmail,
    and $AccountEmailNoDomain va"""

    resource_types: list[ResourceTypeOrStr] = Field(alias="ResourceTypes")
    """An array of strings that define which types of data that the source account shares with the monitoring
    account."""

    sink_identifier: str = Field(alias="SinkIdentifier")
    """The ARN of the sink to use to create this link. You can use ListSinks to find the ARNs of sinks. For more
    information about sinks, see CreateSink."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Assigns one or more tags (key-value pairs) to the link. Tags can help you organize and categorize your resources.
    You can also use them to scope user permissions by granting a user permission to access or change only resources
    with certain tag values. For more information about using tags to control access, see Controlling access to Amazon
    Web Services resources using tags."""

    link_configuration: Optional[LinkConfiguration] = Field(default=UNSET, alias="LinkConfiguration")


class CreateLinkRequestDict(TypedDict):
    label_template: str
    resource_types: list[ResourceTypeOrStr]
    sink_identifier: str
    tags: NotRequired[dict[str, str]]
    link_configuration: NotRequired[LinkConfigurationDict]
