from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .processor import Processor, ProcessorDict


class PutTransformerRequest(SdkBaseModel):
    log_group_identifier: str = Field(alias="logGroupIdentifier")
    """Specify either the name or ARN of the log group to create the transformer for."""

    transformer_config: list[Processor] = Field(alias="transformerConfig")
    """This structure contains the configuration of this log transformer. A log transformer is an array of processors,
    where each processor applies one type of transformation to the log events that are ingested."""


class PutTransformerRequestDict(TypedDict):
    log_group_identifier: str
    transformer_config: list[ProcessorDict]
