from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dimension_filter import DimensionFilter, DimensionFilterDict
from .enums.recently_active import RecentlyActiveOrStr


class ListMetricsInput(SdkBaseModel):
    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """The metric namespace to filter against. Only the namespace that matches exactly will be returned."""

    metric_name: Optional[str] = Field(default=UNSET, alias="MetricName")
    """The name of the metric to filter against. Only the metrics with names that match exactly will be returned."""

    dimensions: Optional[list[DimensionFilter]] = Field(default=UNSET, alias="Dimensions")
    """The dimensions to filter against. Only the dimension with names that match exactly will be returned. If you
    specify one dimension name and a metric has that dimension and also other dimensions, it will be returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned by a previous call to indicate that there is more data available."""

    recently_active: Optional[RecentlyActiveOrStr] = Field(default=UNSET, alias="RecentlyActive")
    """To filter the results to show only metrics that have had data points published in the past three hours, specify
    this parameter with a value of PT3H. This is the only valid value for this parameter. The results that are returned
    are an approximation of the value you specify. There is a low probability that the returned results include metrics
    with last published data as much as 50 minutes more than the specified time interval."""

    include_linked_accounts: Optional[bool] = Field(default=UNSET, alias="IncludeLinkedAccounts")
    """If you are using this operation in a monitoring account, specify true to include metrics from source accounts in
    the returned data. The default is false."""

    owning_account: Optional[str] = Field(default=UNSET, alias="OwningAccount")
    """When you use this operation in a monitoring account, use this field to return metrics only from one source
    account. To do so, specify that source account ID in this field, and also specify true for IncludeLinkedAccounts."""


class ListMetricsInputDict(TypedDict):
    namespace: NotRequired[str]
    metric_name: NotRequired[str]
    dimensions: NotRequired[list[DimensionFilterDict]]
    next_token: NotRequired[str]
    recently_active: NotRequired[RecentlyActiveOrStr]
    include_linked_accounts: NotRequired[bool]
    owning_account: NotRequired[str]
