from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WarmUpConfiguration(SdkBaseModel):
    warm_up_period_duration_in_minutes: int = Field(alias="WarmUpPeriodDurationInMinutes")
    """The length of the warm-up period, in minutes. After you create or update the alarm, the alarm stays in
    INSUFFICIENT_DATA for this duration. During this time, the alarm does not perform alarm actions. You can change this
    value at any time, including after the warm-up period ends. If you change it after the warm-up period ends, the new
    value does not restart the warm-up period."""

    only_start_evaluating_after_warm_up_period_ends: Optional[bool] = Field(
        default=UNSET, alias="OnlyStartEvaluatingAfterWarmUpPeriodEnds"
    )
    """Specifies whether the alarm waits for the full warm-up period before it starts to evaluate. The default is false.
    If true, the alarm waits the entire WarmUpPeriodDurationInMinutes before it starts to evaluate, even if metric data
    arrives earlier. If false, the alarm ends the warm-up period early. Evaluation begins as soon as the alarm has
    enough metric data to fill its evaluation window."""


class WarmUpConfigurationDict(TypedDict):
    warm_up_period_duration_in_minutes: int
    only_start_evaluating_after_warm_up_period_ends: NotRequired[bool]
