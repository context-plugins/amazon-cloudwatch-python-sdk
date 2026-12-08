from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .partial_failure import PartialFailure, PartialFailureDict


class EnableInsightRulesOutput(SdkBaseModel):
    failures: Optional[list[PartialFailure]] = Field(default=UNSET, alias="Failures")
    """An array listing the rules that could not be enabled. You cannot disable or enable built-in rules."""


class EnableInsightRulesOutputDict(TypedDict):
    failures: NotRequired[list[PartialFailureDict]]
