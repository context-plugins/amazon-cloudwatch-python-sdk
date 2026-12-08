from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InsightRule(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the rule."""

    state: str = Field(alias="State")
    """Indicates whether the rule is enabled or disabled."""

    schema_value: str = Field(alias="Schema")
    """For rules that you create, this is always {"Name": "CloudWatchLogRule", "Version": 1}. For managed rules, this is
    {"Name": "ServiceLogRule", "Version": 1}"""

    definition: str = Field(alias="Definition")
    """The definition of the rule, as a JSON object. The definition contains the keywords used to define contributors,
    the value to aggregate on if this rule returns a sum instead of a count, and the filters. For details on the valid
    syntax, see Contributor Insights Rule Syntax."""

    managed_rule: Optional[bool] = Field(default=UNSET, alias="ManagedRule")
    """An optional built-in rule that Amazon Web Services manages."""

    apply_on_transformed_logs: Optional[bool] = Field(default=UNSET, alias="ApplyOnTransformedLogs")
    """Displays whether the rule is evaluated on the transformed versions of logs, for log groups that have Log
    transformation enabled. If this is false, log events are evaluated before they are transformed."""


class InsightRuleDict(TypedDict):
    name: str
    state: str
    schema_value: str
    definition: str
    managed_rule: NotRequired[bool]
    apply_on_transformed_logs: NotRequired[bool]
