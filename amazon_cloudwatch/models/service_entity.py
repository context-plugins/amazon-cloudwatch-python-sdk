from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceEntity(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type of the service entity."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the service."""

    environment: Optional[str] = Field(default=UNSET, alias="Environment")
    """The environment where the service is deployed."""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="AwsAccountId")
    """The Amazon Web Services account ID where the service is located. Provide this value only for cross-account
    access."""


class ServiceEntityDict(TypedDict):
    type_: NotRequired[str]
    name: NotRequired[str]
    environment: NotRequired[str]
    aws_account_id: NotRequired[str]
