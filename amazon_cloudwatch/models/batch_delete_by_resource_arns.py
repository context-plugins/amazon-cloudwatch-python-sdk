from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.instrumentation_type import InstrumentationTypeOrStr


class BatchDeleteByResourceArns(SdkBaseModel):
    resource_arns: list[str] = Field(alias="ResourceArns")
    """List of resource ARNs to delete."""

    instrumentation_type: InstrumentationTypeOrStr = Field(alias="InstrumentationType")
    """Instrumentation type: BREAKPOINT or PROBE."""


class BatchDeleteByResourceArnsDict(TypedDict):
    resource_arns: list[str]
    instrumentation_type: InstrumentationTypeOrStr
