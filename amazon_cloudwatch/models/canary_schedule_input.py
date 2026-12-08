from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retry_config_input import RetryConfigInput, RetryConfigInputDict


class CanaryScheduleInput(SdkBaseModel):
    expression: str = Field(alias="Expression")
    """A rate expression or a cron expression that defines how often the canary is to run. For a rate expression, The
    syntax is rate(number unit). unit can be minute, minutes, or hour. For example, rate(1 minute) runs the canary once
    a minute, rate(10 minutes) runs it once every 10 minutes, and rate(1 hour) runs it once every hour. You can specify
    a frequency between rate(1 minute) and rate(1 hour). Specifying rate(0 minute) or rate(0 hour) is a special value
    that causes the canary to run only once when it is started. Use cron(expression) to specify a cron expression. You
    can't schedule a canary to w"""

    duration_in_seconds: Optional[int] = Field(default=UNSET, alias="DurationInSeconds")
    """How long, in seconds, for the canary to continue making regular runs according to the schedule in the Expression
    value. If you specify 0, the canary continues making runs until you stop it. If you omit this field, the default of
    0 is used."""

    retry_config: Optional[RetryConfigInput] = Field(default=UNSET, alias="RetryConfig")


class CanaryScheduleInputDict(TypedDict):
    expression: str
    duration_in_seconds: NotRequired[int]
    retry_config: NotRequired[RetryConfigInputDict]
