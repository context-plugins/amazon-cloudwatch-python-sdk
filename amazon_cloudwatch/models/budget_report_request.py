from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BudgetReportRequest(SdkBaseModel):
    timestamp: str = Field(alias="Timestamp")
    """The date and time that you want the report to be for. It is expressed as the number of milliseconds since Jan 1,
    1970 00:00:00 UTC."""

    slo_ids: list[str] = Field(alias="SloIds")
    """An array containing the IDs of the service level objectives that you want to include in the report."""


class BudgetReportRequestDict(TypedDict):
    timestamp: str
    slo_ids: list[str]
