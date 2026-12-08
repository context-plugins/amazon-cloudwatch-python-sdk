from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListLinksItem(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the link."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The random ID string that Amazon Web Services generated as part of the link ARN."""

    label: Optional[str] = Field(default=UNSET, alias="Label")
    """The label that was assigned to this link at creation, with the variables resolved to their actual values."""

    resource_types: Optional[list[str]] = Field(default=UNSET, alias="ResourceTypes")
    """The resource types supported by this link."""

    sink_arn: Optional[str] = Field(default=UNSET, alias="SinkArn")
    """The ARN of the sink that this link is attached to."""


class ListLinksItemDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    label: NotRequired[str]
    resource_types: NotRequired[list[str]]
    sink_arn: NotRequired[str]
