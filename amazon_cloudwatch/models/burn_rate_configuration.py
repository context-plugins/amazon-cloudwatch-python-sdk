from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BurnRateConfiguration(SdkBaseModel):
    look_back_window_minutes: int = Field(alias="LookBackWindowMinutes")
    """The number of minutes to use as the look-back window."""


class BurnRateConfigurationDict(TypedDict):
    look_back_window_minutes: int
