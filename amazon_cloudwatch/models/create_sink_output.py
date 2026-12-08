from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateSinkOutput(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the sink that is newly created."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The random ID string that Amazon Web Services generated as part of the sink ARN."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the sink."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the sink."""


class CreateSinkOutputDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    tags: NotRequired[dict[str, str]]
