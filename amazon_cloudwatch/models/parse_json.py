from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ParseJson(SdkBaseModel):
    source: Optional[str] = UNSET
    """Path to the field in the log event that will be parsed. Use dot notation to access child fields. For example,
    store.book"""

    destination: Optional[str] = UNSET
    """The location to put the parsed key value pair into. If you omit this parameter, it is placed under the root
    node."""


class ParseJsonDict(TypedDict):
    source: NotRequired[str]
    destination: NotRequired[str]
