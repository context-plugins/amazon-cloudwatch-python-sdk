from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceConflict(SdkBaseModel):
    message: Optional[str] = UNSET


class ResourceConflictDict(TypedDict):
    message: NotRequired[str]
