from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DashboardNotFoundError(SdkBaseModel):
    message: Optional[str] = UNSET


class DashboardNotFoundErrorDict(TypedDict):
    message: NotRequired[str]
