from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .log_group_impact import LogGroupImpact, LogGroupImpactDict


class DryRunResult(SdkBaseModel):
    total_matched_log_groups: Optional[int] = Field(default=UNSET, alias="totalMatchedLogGroups")
    """The number of log groups in the scope of the policy that were analyzed. This value is the sum of
    increasedRetentionLogGroupCount, decreasedRetentionLogGroupCount, and unchangedRetentionLogGroupCount, and does not
    include log groups that could not be analyzed."""

    increased_retention_log_group_count: Optional[int] = Field(default=UNSET, alias="increasedRetentionLogGroupCount")
    """The number of log groups whose effective retention period would become longer."""

    decreased_retention_log_group_count: Optional[int] = Field(default=UNSET, alias="decreasedRetentionLogGroupCount")
    """The number of log groups whose effective retention period would become shorter."""

    unchanged_retention_log_group_count: Optional[int] = Field(default=UNSET, alias="unchangedRetentionLogGroupCount")
    """The number of log groups whose effective retention period would not change."""

    failed_analysis_count: Optional[int] = Field(default=UNSET, alias="failedAnalysisCount")
    """The number of log groups in the scope of the policy that could not be analyzed. These log groups are not included
    in totalMatchedLogGroups."""

    top_log_groups_impacted: Optional[list[LogGroupImpact]] = Field(default=UNSET, alias="topLogGroupsImpacted")
    """Up to 20 log groups in the scope of the policy, sorted by stored bytes in descending order. This list can include
    log groups whose effective retention period would not change."""


class DryRunResultDict(TypedDict):
    total_matched_log_groups: NotRequired[int]
    increased_retention_log_group_count: NotRequired[int]
    decreased_retention_log_group_count: NotRequired[int]
    unchanged_retention_log_group_count: NotRequired[int]
    failed_analysis_count: NotRequired[int]
    top_log_groups_impacted: NotRequired[list[LogGroupImpactDict]]
