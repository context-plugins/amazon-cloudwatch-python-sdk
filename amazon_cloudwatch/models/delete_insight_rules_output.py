from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .partial_failure import PartialFailure, PartialFailureDict


class DeleteInsightRulesOutput(SdkBaseModel):
    failures: Optional[list[PartialFailure]] = Field(default=UNSET, alias="Failures")
    """An array listing the rules that could not be deleted. You cannot delete built-in rules."""


class DeleteInsightRulesOutputDict(TypedDict):
    failures: NotRequired[list[PartialFailureDict]]
