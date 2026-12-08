from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .processor import Processor, ProcessorDict


class TestTransformerRequest(SdkBaseModel):
    transformer_config: list[Processor] = Field(alias="transformerConfig")
    """This structure contains the configuration of this log transformer that you want to test. A log transformer is an
    array of processors, where each processor applies one type of transformation to the log events that are ingested."""

    log_event_messages: list[str] = Field(alias="logEventMessages")
    """An array of the raw log events that you want to use to test this transformer."""


class TestTransformerRequestDict(TypedDict):
    transformer_config: list[ProcessorDict]
    log_event_messages: list[str]
