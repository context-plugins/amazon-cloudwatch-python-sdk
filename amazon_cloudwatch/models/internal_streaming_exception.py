from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalStreamingException(SdkBaseModel):
    message: Optional[str] = UNSET


class InternalStreamingExceptionDict(TypedDict):
    message: NotRequired[str]
