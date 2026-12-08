from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.event_source import EventSourceOrStr
from .enums.ocsf_version import OcsfVersionOrStr


class ParseToOcsf(SdkBaseModel):
    source: Optional[str] = UNSET
    """The path to the field in the log event that you want to parse. If you omit this value, the whole log message is
    parsed."""

    event_source: EventSourceOrStr = Field(alias="eventSource")
    """Specify the service or process that produces the log events that will be converted with this processor."""

    ocsf_version: OcsfVersionOrStr = Field(alias="ocsfVersion")
    """Specify which version of the OCSF schema to use for the transformed log events."""

    mapping_version: Optional[str] = Field(default=UNSET, alias="mappingVersion")
    """The version of the OCSF mapping to use for parsing log data."""


class ParseToOcsfDict(TypedDict):
    source: NotRequired[str]
    event_source: EventSourceOrStr
    ocsf_version: OcsfVersionOrStr
    mapping_version: NotRequired[str]
