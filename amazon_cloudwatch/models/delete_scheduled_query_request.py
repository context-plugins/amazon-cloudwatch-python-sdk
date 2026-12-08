from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteScheduledQueryRequest(SdkBaseModel):
    identifier: str
    """The ARN or name of the scheduled query to delete."""


class DeleteScheduledQueryRequestDict(TypedDict):
    identifier: str
