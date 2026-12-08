from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteSubscriptionFilterRequest(SdkBaseModel):
    log_group_name: str = Field(alias="logGroupName")
    """The name of the log group."""

    filter_name: str = Field(alias="filterName")
    """The name of the subscription filter."""


class DeleteSubscriptionFilterRequestDict(TypedDict):
    log_group_name: str
    filter_name: str
