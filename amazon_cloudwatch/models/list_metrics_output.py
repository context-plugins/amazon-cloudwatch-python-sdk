from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric import Metric, MetricDict


class ListMetricsOutput(SdkBaseModel):
    metrics: Optional[list[Metric]] = Field(default=UNSET, alias="Metrics")
    """The metrics that match your request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token that marks the start of the next batch of returned results."""

    owning_accounts: Optional[list[str]] = Field(default=UNSET, alias="OwningAccounts")
    """If you are using this operation in a monitoring account, this array contains the account IDs of the source
    accounts where the metrics in the returned data are from. This field is a 1:1 mapping between each metric that is
    returned and the ID of the owning account."""


class ListMetricsOutputDict(TypedDict):
    metrics: NotRequired[list[MetricDict]]
    next_token: NotRequired[str]
    owning_accounts: NotRequired[list[str]]
