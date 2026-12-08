from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StopQueryResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    """This is true if the query was stopped by the StopQuery operation."""


class StopQueryResponseDict(TypedDict):
    success: NotRequired[bool]
