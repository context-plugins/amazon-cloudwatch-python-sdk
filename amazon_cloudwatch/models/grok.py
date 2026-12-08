from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Grok(SdkBaseModel):
    source: Optional[str] = UNSET
    """The path to the field in the log event that you want to parse. If you omit this value, the whole log message is
    parsed."""

    match: str
    """The grok pattern to match against the log event. For a list of supported grok patterns, see Supported grok
    patterns."""


class GrokDict(TypedDict):
    source: NotRequired[str]
    match: str
