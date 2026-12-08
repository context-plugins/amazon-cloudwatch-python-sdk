from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class PutInsightRuleInput(SdkBaseModel):
    rule_name: str = Field(alias="RuleName")
    """A unique name for the rule."""

    rule_state: Optional[str] = Field(default=UNSET, alias="RuleState")
    """The state of the rule. Valid values are ENABLED and DISABLED."""

    rule_definition: str = Field(alias="RuleDefinition")
    """The definition of the rule, as a JSON object. For details on the valid syntax, see Contributor Insights Rule
    Syntax."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of key-value pairs to associate with the Contributor Insights rule. You can associate as many as 50 tags
    with a rule. Tags can help you organize and categorize your resources. You can also use them to scope user
    permissions, by granting a user permission to access or change only the resources that have certain tag values. To
    be able to associate tags with a rule, you must have the cloudwatch:TagResource permission in addition to the
    cloudwatch:PutInsightRule permission. If you are using this operation to update an existing Contributor Insights
    rule, any tags you specify in this paramete"""

    apply_on_transformed_logs: Optional[bool] = Field(default=UNSET, alias="ApplyOnTransformedLogs")
    """Specify true to have this rule evaluate log events after they have been transformed by Log transformation. If you
    specify true, then the log events in log groups that have transformers will be evaluated by Contributor Insights
    after being transformed. Log groups that don't have transformers will still have their original log events evaluated
    by Contributor Insights. The default is false If a log group has a transformer, and transformation fails for some
    log events, those log events won't be evaluated by Contributor Insights. For information about investigating log
    transformation failures, see"""


class PutInsightRuleInputDict(TypedDict):
    rule_name: str
    rule_state: NotRequired[str]
    rule_definition: str
    tags: NotRequired[list[TagModelDict]]
    apply_on_transformed_logs: NotRequired[bool]
