from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LogGroupField(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of a log field."""

    percent: Optional[int] = UNSET
    """The percentage of log events queried that contained the field."""


class LogGroupFieldDict(TypedDict):
    name: NotRequired[str]
    percent: NotRequired[int]
