from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeMetricFiltersRequest(SdkBaseModel):
    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """The name of the log group."""

    filter_name_prefix: Optional[str] = Field(default=UNSET, alias="filterNamePrefix")
    """The prefix to match. CloudWatch Logs uses the value that you set here only if you also include the logGroupName
    parameter in your request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    limit: Optional[int] = UNSET
    """The maximum number of items returned. If you don't specify a value, the default is up to 50 items."""

    metric_name: Optional[str] = Field(default=UNSET, alias="metricName")
    """Filters results to include only those with the specified metric name. If you include this parameter in your
    request, you must also include the metricNamespace parameter."""

    metric_namespace: Optional[str] = Field(default=UNSET, alias="metricNamespace")
    """Filters results to include only those in the specified namespace. If you include this parameter in your request,
    you must also include the metricName parameter."""


class DescribeMetricFiltersRequestDict(TypedDict):
    log_group_name: NotRequired[str]
    filter_name_prefix: NotRequired[str]
    next_token: NotRequired[str]
    limit: NotRequired[int]
    metric_name: NotRequired[str]
    metric_namespace: NotRequired[str]
