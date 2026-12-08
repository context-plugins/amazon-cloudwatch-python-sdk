from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.budget_status import BudgetStatusOrStr
from .enums.evaluation_type import EvaluationTypeOrStr
from .goal import Goal, GoalDict
from .request_based_service_level_indicator import (
    RequestBasedServiceLevelIndicator,
    RequestBasedServiceLevelIndicatorDict,
)
from .service_level_indicator import ServiceLevelIndicator, ServiceLevelIndicatorDict


class ServiceLevelObjectiveBudgetReport(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The ARN of the SLO that this report is for."""

    name: str = Field(alias="Name")
    """The name of the SLO that this report is for."""

    evaluation_type: Optional[EvaluationTypeOrStr] = Field(default=UNSET, alias="EvaluationType")
    """Displays whether this budget report is for a period-based SLO or a request-based SLO."""

    budget_status: BudgetStatusOrStr = Field(alias="BudgetStatus")
    """The status of this SLO, as it relates to the error budget for the entire time interval. OK means that the SLO had
    remaining budget above the warning threshold, as of the time that you specified in TimeStamp. WARNING means that the
    SLO's remaining budget was below the warning threshold, as of the time that you specified in TimeStamp. BREACHED
    means that the SLO's budget was exhausted, as of the time that you specified in TimeStamp. INSUFFICIENT_DATA means
    that the specified start and end times were before the SLO was created, or that attainment data is missing."""

    attainment: Optional[float] = Field(default=UNSET, alias="Attainment")
    """A number between 0 and 100 that represents the success percentage of your application compared to the goal set by
    the SLO. If this is a period-based SLO, the number is the percentage of time periods that the service has attained
    the SLO's attainment goal, as of the time of the request. If this is a request-based SLO, the number is the number
    of successful requests divided by the number of total requests, multiplied by 100, during the time range that you
    specified in your request."""

    total_budget_seconds: Optional[int] = Field(default=UNSET, alias="TotalBudgetSeconds")
    """The total number of seconds in the error budget for the interval. This field is included only if the SLO is a
    period-based SLO."""

    budget_seconds_remaining: Optional[int] = Field(default=UNSET, alias="BudgetSecondsRemaining")
    """The budget amount remaining before the SLO status becomes BREACHING, at the time specified in the Timestemp
    parameter of the request. If this value is negative, then the SLO is already in BREACHING status. This field is
    included only if the SLO is a period-based SLO."""

    total_budget_requests: Optional[int] = Field(default=UNSET, alias="TotalBudgetRequests")
    """This field is displayed only for request-based SLOs. It displays the total number of failed requests that can be
    tolerated during the time range between the start of the interval and the time stamp supplied in the budget report
    request. It is based on the total number of requests that occurred, and the percentage specified in the attainment
    goal. If the number of failed requests matches this number or is higher, then this SLO is currently breaching. This
    number can go up and down between reports with different time stamps, based on both how many total requests
    occur."""

    budget_requests_remaining: Optional[int] = Field(default=UNSET, alias="BudgetRequestsRemaining")
    """This field is displayed only for request-based SLOs. It displays the number of failed requests that can be
    tolerated before any more successful requests occur, and still have the application meet its SLO goal. This number
    can go up and down between different reports, based on both how many successful requests and how many failed
    requests occur in that time."""

    sli: Optional[ServiceLevelIndicator] = Field(default=UNSET, alias="Sli")
    request_based_sli: Optional[RequestBasedServiceLevelIndicator] = Field(default=UNSET, alias="RequestBasedSli")
    goal: Optional[Goal] = Field(default=UNSET, alias="Goal")


class ServiceLevelObjectiveBudgetReportDict(TypedDict):
    arn: str
    name: str
    evaluation_type: NotRequired[EvaluationTypeOrStr]
    budget_status: BudgetStatusOrStr
    attainment: NotRequired[float]
    total_budget_seconds: NotRequired[int]
    budget_seconds_remaining: NotRequired[int]
    total_budget_requests: NotRequired[int]
    budget_requests_remaining: NotRequired[int]
    sli: NotRequired[ServiceLevelIndicatorDict]
    request_based_sli: NotRequired[RequestBasedServiceLevelIndicatorDict]
    goal: NotRequired[GoalDict]
