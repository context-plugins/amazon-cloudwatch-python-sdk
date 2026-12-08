from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capture_limits_config import CaptureLimitsConfig, CaptureLimitsConfigDict


class CodeCaptureConfiguration(SdkBaseModel):
    capture_arguments: Optional[list[str]] = Field(default=UNSET, alias="CaptureArguments")
    """The function arguments to capture. Omit to capture defaults, use an empty list to capture none, use ["*"] to
    capture all arguments, or specify argument names to capture selectively (up to 10 entries)."""

    capture_return: Optional[bool] = Field(default=UNSET, alias="CaptureReturn")
    """Whether to capture the return value. Defaults to false."""

    capture_stack_trace: Optional[bool] = Field(default=UNSET, alias="CaptureStackTrace")
    """Whether to capture a stack trace when the instrumentation point is hit. Defaults to true."""

    capture_locals: Optional[list[str]] = Field(default=UNSET, alias="CaptureLocals")
    """The local variables to capture by name. Omit or pass an empty list to capture none. You can specify up to 20
    names."""

    capture_limits: CaptureLimitsConfig = Field(alias="CaptureLimits")


class CodeCaptureConfigurationDict(TypedDict):
    capture_arguments: NotRequired[list[str]]
    capture_return: NotRequired[bool]
    capture_stack_trace: NotRequired[bool]
    capture_locals: NotRequired[list[str]]
    capture_limits: CaptureLimitsConfigDict
