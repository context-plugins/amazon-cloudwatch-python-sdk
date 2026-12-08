from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GroupDisassociateRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The ARN of the canary that you want to remove from the specified group."""


class GroupDisassociateRequestDict(TypedDict):
    resource_arn: str
