from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .partial_failure import PartialFailure, PartialFailureDict


class DisableInsightRulesOutput(SdkBaseModel):
    failures: Optional[list[PartialFailure]] = Field(default=UNSET, alias="Failures")
    """An array listing the rules that could not be disabled. You cannot disable built-in rules."""


class DisableInsightRulesOutputDict(TypedDict):
    failures: NotRequired[list[PartialFailureDict]]
