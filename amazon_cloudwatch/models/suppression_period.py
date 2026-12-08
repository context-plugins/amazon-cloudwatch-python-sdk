from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.suppression_unit import SuppressionUnitOrStr


class SuppressionPeriod(SdkBaseModel):
    value: Optional[int] = UNSET
    """Specifies the number of seconds, minutes or hours to suppress this anomaly. There is no maximum."""

    suppression_unit: Optional[SuppressionUnitOrStr] = Field(default=UNSET, alias="suppressionUnit")
    """Specifies whether the value of value is in seconds, minutes, or hours."""


class SuppressionPeriodDict(TypedDict):
    value: NotRequired[int]
    suppression_unit: NotRequired[SuppressionUnitOrStr]
