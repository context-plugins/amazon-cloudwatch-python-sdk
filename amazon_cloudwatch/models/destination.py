from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Destination(SdkBaseModel):
    destination_name: Optional[str] = Field(default=UNSET, alias="destinationName")
    """The name of the destination."""

    target_arn: Optional[str] = Field(default=UNSET, alias="targetArn")
    """The Amazon Resource Name (ARN) of the physical target where the log events are delivered (for example, a Kinesis
    stream)."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """A role for impersonation, used when delivering log events to the target."""

    access_policy: Optional[str] = Field(default=UNSET, alias="accessPolicy")
    """An IAM policy document that governs which Amazon Web Services accounts can create subscription filters against
    this destination."""

    arn: Optional[str] = UNSET
    """The ARN of this destination."""

    creation_time: Optional[int] = Field(default=UNSET, alias="creationTime")
    """The creation time of the destination, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC."""


class DestinationDict(TypedDict):
    destination_name: NotRequired[str]
    target_arn: NotRequired[str]
    role_arn: NotRequired[str]
    access_policy: NotRequired[str]
    arn: NotRequired[str]
    creation_time: NotRequired[int]
