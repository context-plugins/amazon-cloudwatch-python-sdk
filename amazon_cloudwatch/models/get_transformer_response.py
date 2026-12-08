from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .processor import Processor, ProcessorDict


class GetTransformerResponse(SdkBaseModel):
    log_group_identifier: Optional[str] = Field(default=UNSET, alias="logGroupIdentifier")
    """The ARN of the log group that you specified in your request."""

    creation_time: Optional[int] = Field(default=UNSET, alias="creationTime")
    """The creation time of the transformer, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC."""

    last_modified_time: Optional[int] = Field(default=UNSET, alias="lastModifiedTime")
    """The date and time when this transformer was most recently modified, expressed as the number of milliseconds after
    Jan 1, 1970 00:00:00 UTC."""

    transformer_config: Optional[list[Processor]] = Field(default=UNSET, alias="transformerConfig")
    """This sructure contains the configuration of the requested transformer."""


class GetTransformerResponseDict(TypedDict):
    log_group_identifier: NotRequired[str]
    creation_time: NotRequired[int]
    last_modified_time: NotRequired[int]
    transformer_config: NotRequired[list[ProcessorDict]]
