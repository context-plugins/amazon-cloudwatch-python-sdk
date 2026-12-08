from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .partial_failure import PartialFailure, PartialFailureDict


class PutManagedInsightRulesOutput(SdkBaseModel):
    failures: Optional[list[PartialFailure]] = Field(default=UNSET, alias="Failures")
    """An array that lists the rules that could not be enabled."""


class PutManagedInsightRulesOutputDict(TypedDict):
    failures: NotRequired[list[PartialFailureDict]]
