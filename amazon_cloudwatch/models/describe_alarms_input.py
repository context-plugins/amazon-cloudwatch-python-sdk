from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.alarm_type import AlarmTypeOrStr
from .enums.state_value_describe_alarms_input import StateValueDescribeAlarmsInputOrStr


class DescribeAlarmsInput(SdkBaseModel):
    alarm_names: Optional[list[str]] = Field(default=UNSET, alias="AlarmNames")
    """The names of the alarms to retrieve information about."""

    alarm_name_prefix: Optional[str] = Field(default=UNSET, alias="AlarmNamePrefix")
    """An alarm name prefix. If you specify this parameter, you receive information about all alarms that have names
    that start with this prefix. If this parameter is specified, you cannot specify AlarmNames."""

    alarm_types: Optional[list[AlarmTypeOrStr]] = Field(default=UNSET, alias="AlarmTypes")
    """Use this parameter to specify whether you want the operation to return metric alarms, composite alarms, or log
    alarms. If you omit this parameter, only metric alarms are returned, even if composite alarms or log alarms exist in
    the account. For example, if you omit this parameter or specify MetricAlarms, the operation returns only a list of
    metric alarms. It does not return any composite alarms or log alarms, even if they exist in the account. If you
    specify CompositeAlarms, the operation returns only a list of composite alarms, and does not return any metric
    alarms or log alarms. If you speci"""

    children_of_alarm_name: Optional[str] = Field(default=UNSET, alias="ChildrenOfAlarmName")
    """If you use this parameter and specify the name of a composite alarm, the operation returns information about the
    "children" alarms of the alarm you specify. These are the metric alarms and composite alarms referenced in the
    AlarmRule field of the composite alarm that you specify in ChildrenOfAlarmName. Information about the composite
    alarm that you name in ChildrenOfAlarmName is not returned. If you specify ChildrenOfAlarmName, you cannot specify
    any other parameters in the request except for MaxRecords and NextToken. If you do so, you receive a validation
    error. Only the Alarm Name, ARN, Stat"""

    parents_of_alarm_name: Optional[str] = Field(default=UNSET, alias="ParentsOfAlarmName")
    """If you use this parameter and specify the name of a metric or composite alarm, the operation returns information
    about the "parent" alarms of the alarm you specify. These are the composite alarms that have AlarmRule parameters
    that reference the alarm named in ParentsOfAlarmName. Information about the alarm that you specify in
    ParentsOfAlarmName is not returned. If you specify ParentsOfAlarmName, you cannot specify any other parameters in
    the request except for MaxRecords and NextToken. If you do so, you receive a validation error. Only the Alarm Name
    and ARN are returned by this operation whe"""

    state_value: Optional[StateValueDescribeAlarmsInputOrStr] = Field(default=UNSET, alias="StateValue")
    """Specify this parameter to receive information only about alarms that are currently in the state that you
    specify."""

    action_prefix: Optional[str] = Field(default=UNSET, alias="ActionPrefix")
    """Use this parameter to filter the results of the operation to only those alarms that use a certain alarm action.
    For example, you could specify the ARN of an SNS topic to find all alarms that send notifications to that topic."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of alarm descriptions to retrieve."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned by a previous call to indicate that there is more data available."""


class DescribeAlarmsInputDict(TypedDict):
    alarm_names: NotRequired[list[str]]
    alarm_name_prefix: NotRequired[str]
    alarm_types: NotRequired[list[AlarmTypeOrStr]]
    children_of_alarm_name: NotRequired[str]
    parents_of_alarm_name: NotRequired[str]
    state_value: NotRequired[StateValueDescribeAlarmsInputOrStr]
    action_prefix: NotRequired[str]
    max_records: NotRequired[int]
    next_token: NotRequired[str]
