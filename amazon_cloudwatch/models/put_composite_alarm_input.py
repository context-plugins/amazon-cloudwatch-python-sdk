from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_configuration import ActionConfiguration, ActionConfigurationDict
from .tag_model import TagModel, TagModelDict


class PutCompositeAlarmInput(SdkBaseModel):
    actions_enabled: Optional[bool] = Field(default=UNSET, alias="ActionsEnabled")
    """Indicates whether actions should be executed during any changes to the alarm state of the composite alarm. The
    default is TRUE."""

    alarm_actions: Optional[list[str]] = Field(default=UNSET, alias="AlarmActions")
    """The actions to execute when this alarm transitions to the ALARM state from any other state. Each action is
    specified as an Amazon Resource Name (ARN). Valid Values: ] Amazon SNS actions:
    arn:aws:sns:region:account-id:sns-topic-name Lambda actions: Invoke the latest version of a Lambda function:
    arn:aws:lambda:region:account-id:function:function-name Invoke a specific version of a Lambda function:
    arn:aws:lambda:region:account-id:function:function-name:version-number Invoke a function by using an alias Lambda
    function: arn:aws:lambda:region:account-id:function:function-name:alias-name Systems M"""

    alarm_description: Optional[str] = Field(default=UNSET, alias="AlarmDescription")
    """The description for the composite alarm."""

    alarm_name: str = Field(alias="AlarmName")
    """The name for the composite alarm. This name must be unique within the Region."""

    alarm_rule: str = Field(alias="AlarmRule")
    """An expression that specifies which other alarms are to be evaluated to determine this composite alarm's state.
    For each alarm that you reference, you designate a function that specifies whether that alarm needs to be in ALARM
    state, OK state, or INSUFFICIENT_DATA state. You can use operators (AND, OR and NOT) to combine multiple functions
    in a single expression. You can use parenthesis to logically group the functions in your expression. You can use
    either alarm names or ARNs to reference the other alarms that are to be evaluated. Functions can include the
    following: ALARM("alarm-name or alarm"""

    insufficient_data_actions: Optional[list[str]] = Field(default=UNSET, alias="InsufficientDataActions")
    """The actions to execute when this alarm transitions to the INSUFFICIENT_DATA state from any other state. Each
    action is specified as an Amazon Resource Name (ARN). Valid Values: ] Amazon SNS actions:
    arn:aws:sns:region:account-id:sns-topic-name Lambda actions: Invoke the latest version of a Lambda function:
    arn:aws:lambda:region:account-id:function:function-name Invoke a specific version of a Lambda function:
    arn:aws:lambda:region:account-id:function:function-name:version-number Invoke a function by using an alias Lambda
    function: arn:aws:lambda:region:account-id:function:function-name:alias-na"""

    ok_actions: Optional[list[str]] = Field(default=UNSET, alias="OKActions")
    """The actions to execute when this alarm transitions to an OK state from any other state. Each action is specified
    as an Amazon Resource Name (ARN). Valid Values: ] Amazon SNS actions: arn:aws:sns:region:account-id:sns-topic-name
    Lambda actions: Invoke the latest version of a Lambda function:
    arn:aws:lambda:region:account-id:function:function-name Invoke a specific version of a Lambda function:
    arn:aws:lambda:region:account-id:function:function-name:version-number Invoke a function by using an alias Lambda
    function: arn:aws:lambda:region:account-id:function:function-name:alias-name"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of key-value pairs to associate with the alarm. You can associate as many as 50 tags with an alarm. To be
    able to associate tags with the alarm when you create the alarm, you must have the cloudwatch:TagResource
    permission. Tags can help you organize and categorize your resources. You can also use them to scope user
    permissions by granting a user permission to access or change only resources with certain tag values. If you are
    using this operation to update an existing alarm, any tags you specify in this parameter are ignored. To change the
    tags of an existing alarm, use TagResource or"""

    actions_suppressor: Optional[str] = Field(default=UNSET, alias="ActionsSuppressor")
    """Actions will be suppressed if the suppressor alarm is in the ALARM state. ActionsSuppressor can be an AlarmName
    or an Amazon Resource Name (ARN) from an existing alarm."""

    actions_suppressor_wait_period: Optional[int] = Field(default=UNSET, alias="ActionsSuppressorWaitPeriod")
    """The maximum time in seconds that the composite alarm waits for the suppressor alarm to go into the ALARM state.
    After this time, the composite alarm performs its actions. WaitPeriod is required only when ActionsSuppressor is
    specified."""

    actions_suppressor_extension_period: Optional[int] = Field(default=UNSET, alias="ActionsSuppressorExtensionPeriod")
    """The maximum time in seconds that the composite alarm waits after suppressor alarm goes out of the ALARM state.
    After this time, the composite alarm performs its actions. ExtensionPeriod is required only when ActionsSuppressor
    is specified."""

    action_configuration: Optional[ActionConfiguration] = Field(default=UNSET, alias="ActionConfiguration")


class PutCompositeAlarmInputDict(TypedDict):
    actions_enabled: NotRequired[bool]
    alarm_actions: NotRequired[list[str]]
    alarm_description: NotRequired[str]
    alarm_name: str
    alarm_rule: str
    insufficient_data_actions: NotRequired[list[str]]
    ok_actions: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
    actions_suppressor: NotRequired[str]
    actions_suppressor_wait_period: NotRequired[int]
    actions_suppressor_extension_period: NotRequired[int]
    action_configuration: NotRequired[ActionConfigurationDict]
