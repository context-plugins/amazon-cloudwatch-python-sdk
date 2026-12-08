from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.instrumentation_type import InstrumentationTypeOrStr


class BatchDeleteScope(SdkBaseModel):
    service: str = Field(alias="Service")
    """Service name for the instrumentation configurations."""

    environment: str = Field(alias="Environment")
    """Environment identifier for the instrumentation configurations."""

    instrumentation_type: InstrumentationTypeOrStr = Field(alias="InstrumentationType")
    """Instrumentation type: BREAKPOINT or PROBE."""


class BatchDeleteScopeDict(TypedDict):
    service: str
    environment: str
    instrumentation_type: InstrumentationTypeOrStr
