from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.feedback import FeedbackOrStr
from .enums.resolution_method import ResolutionMethodOrStr
from .enums.severity_level import SeverityLevelOrStr
from .enums.status_amazon_cloud_watch_problem_api import StatusAmazonCloudWatchProblemApiOrStr
from .enums.visibility import VisibilityOrStr


class Problem(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the problem."""

    title: Optional[str] = Field(default=UNSET, alias="Title")
    """The name of the problem."""

    short_name: Optional[str] = Field(default=UNSET, alias="ShortName")
    """The short name of the problem associated with the SNS notification."""

    insights: Optional[str] = Field(default=UNSET, alias="Insights")
    """A detailed analysis of the problem using machine learning."""

    status: Optional[StatusAmazonCloudWatchProblemApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the problem."""

    affected_resource: Optional[str] = Field(default=UNSET, alias="AffectedResource")
    """The resource affected by the problem."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time when the problem started, in epoch seconds."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The time when the problem ended, in epoch seconds."""

    severity_level: Optional[SeverityLevelOrStr] = Field(default=UNSET, alias="SeverityLevel")
    """A measure of the level of impact of the problem."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID for the owner of the resource group affected by the problem."""

    resource_group_name: Optional[str] = Field(default=UNSET, alias="ResourceGroupName")
    """The name of the resource group affected by the problem."""

    feedback: Optional[dict[str, FeedbackOrStr]] = Field(default=UNSET, alias="Feedback")
    """Feedback provided by the user about the problem."""

    recurring_count: Optional[int] = Field(default=UNSET, alias="RecurringCount")
    """The number of times that the same problem reoccurred after the first time it was resolved."""

    last_recurrence_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastRecurrenceTime")
    """The last time that the problem reoccurred after its last resolution."""

    visibility: Optional[VisibilityOrStr] = Field(default=UNSET, alias="Visibility")
    """Specifies whether or not you can view the problem. Updates to ignored problems do not generate notifications."""

    resolution_method: Optional[ResolutionMethodOrStr] = Field(default=UNSET, alias="ResolutionMethod")
    """Specifies how the problem was resolved. If the value is AUTOMATIC, the system resolved the problem. If the value
    is MANUAL, the user resolved the problem. If the value is UNRESOLVED, then the problem is not resolved."""


class ProblemDict(TypedDict):
    id: NotRequired[str]
    title: NotRequired[str]
    short_name: NotRequired[str]
    insights: NotRequired[str]
    status: NotRequired[StatusAmazonCloudWatchProblemApiOrStr]
    affected_resource: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    severity_level: NotRequired[SeverityLevelOrStr]
    account_id: NotRequired[str]
    resource_group_name: NotRequired[str]
    feedback: NotRequired[dict[str, FeedbackOrStr]]
    recurring_count: NotRequired[int]
    last_recurrence_time: NotRequired[RFC3339DateTime]
    visibility: NotRequired[VisibilityOrStr]
    resolution_method: NotRequired[ResolutionMethodOrStr]
