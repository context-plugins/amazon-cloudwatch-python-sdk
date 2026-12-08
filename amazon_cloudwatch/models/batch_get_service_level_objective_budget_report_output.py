from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .service_level_objective_budget_report import (
    ServiceLevelObjectiveBudgetReport,
    ServiceLevelObjectiveBudgetReportDict,
)
from .service_level_objective_budget_report_error import (
    ServiceLevelObjectiveBudgetReportError,
    ServiceLevelObjectiveBudgetReportErrorDict,
)


class BatchGetServiceLevelObjectiveBudgetReportOutput(SdkBaseModel):
    timestamp: str = Field(alias="Timestamp")
    """The date and time that the report is for. It is expressed as the number of milliseconds since Jan 1, 1970
    00:00:00 UTC."""

    reports: list[ServiceLevelObjectiveBudgetReport] = Field(alias="Reports")
    """An array of structures, where each structure is one budget report."""

    errors: list[ServiceLevelObjectiveBudgetReportError] = Field(alias="Errors")
    """An array of structures, where each structure includes an error indicating that one of the requests in the array
    was not valid."""


class BatchGetServiceLevelObjectiveBudgetReportOutputDict(TypedDict):
    timestamp: str
    reports: list[ServiceLevelObjectiveBudgetReportDict]
    errors: list[ServiceLevelObjectiveBudgetReportErrorDict]
