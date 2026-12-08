from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceConflictError(SdkBaseModel):
    message: Optional[str] = UNSET


class ResourceConflictErrorDict(TypedDict):
    message: NotRequired[str]
