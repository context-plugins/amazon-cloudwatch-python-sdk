from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MuteTargets(SdkBaseModel):
    alarm_names: list[str] = Field(alias="AlarmNames")
    """The list of alarm names that this mute rule targets. You can specify up to 100 alarm names. Each alarm name must
    be between 1 and 255 characters in length. The alarm names must match existing alarms in your Amazon Web Services
    account and region."""


class MuteTargetsDict(TypedDict):
    alarm_names: list[str]
