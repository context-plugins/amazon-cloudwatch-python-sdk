from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alarm_tags_propagation import AlarmTagsPropagation, AlarmTagsPropagationDict


class ActionConfiguration(SdkBaseModel):
    alarm_tags_propagation: Optional[AlarmTagsPropagation] = Field(default=UNSET, alias="AlarmTagsPropagation")


class ActionConfigurationDict(TypedDict):
    alarm_tags_propagation: NotRequired[AlarmTagsPropagationDict]
