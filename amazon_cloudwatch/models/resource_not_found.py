from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceNotFound(SdkBaseModel):
    message: Optional[str] = UNSET


class ResourceNotFoundDict(TypedDict):
    message: NotRequired[str]
