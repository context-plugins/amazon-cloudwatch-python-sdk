from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceNotFoundError(SdkBaseModel):
    message: Optional[str] = UNSET


class ResourceNotFoundErrorDict(TypedDict):
    message: NotRequired[str]
