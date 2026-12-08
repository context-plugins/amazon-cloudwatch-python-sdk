from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code import CodeOrStr


class ExportTaskStatus(SdkBaseModel):
    code: Optional[CodeOrStr] = UNSET
    """The status code of the export task."""

    message: Optional[str] = UNSET
    """The status message related to the status code."""


class ExportTaskStatusDict(TypedDict):
    code: NotRequired[CodeOrStr]
    message: NotRequired[str]
