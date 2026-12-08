from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .link_configuration import LinkConfiguration, LinkConfigurationDict


class CreateLinkOutput(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the link that is newly created."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The random ID string that Amazon Web Services generated as part of the link ARN."""

    label: Optional[str] = Field(default=UNSET, alias="Label")
    """The label that you assigned to this link. If the labelTemplate includes variables, this field displays the
    variables resolved to their actual values."""

    label_template: Optional[str] = Field(default=UNSET, alias="LabelTemplate")
    """The exact label template that you specified, with the variables not resolved."""

    resource_types: Optional[list[str]] = Field(default=UNSET, alias="ResourceTypes")
    """The resource types supported by this link."""

    sink_arn: Optional[str] = Field(default=UNSET, alias="SinkArn")
    """The ARN of the sink that is used for this link."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the link."""

    link_configuration: Optional[LinkConfiguration] = Field(default=UNSET, alias="LinkConfiguration")


class CreateLinkOutputDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    label: NotRequired[str]
    label_template: NotRequired[str]
    resource_types: NotRequired[list[str]]
    sink_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    link_configuration: NotRequired[LinkConfigurationDict]
