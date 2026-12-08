from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetScheduledQueryRequest(SdkBaseModel):
    identifier: str
    """The ARN or name of the scheduled query to retrieve."""


class GetScheduledQueryRequestDict(TypedDict):
    identifier: str
