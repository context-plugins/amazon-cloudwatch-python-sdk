from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GroupAssociateRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The ARN of the canary that you want to associate with the specified group."""


class GroupAssociateRequestDict(TypedDict):
    resource_arn: str
