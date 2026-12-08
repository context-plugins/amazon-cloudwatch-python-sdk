from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StatisticSet(SdkBaseModel):
    sample_count: float = Field(alias="SampleCount")
    """The number of samples used for the statistic set."""

    sum: float = Field(alias="Sum")
    """The sum of values for the sample set."""

    minimum: float = Field(alias="Minimum")
    """The minimum value of the sample set."""

    maximum: float = Field(alias="Maximum")
    """The maximum value of the sample set."""


class StatisticSetDict(TypedDict):
    sample_count: float
    sum: float
    minimum: float
    maximum: float
