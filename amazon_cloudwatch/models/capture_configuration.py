from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_capture_configuration import CodeCaptureConfiguration, CodeCaptureConfigurationDict


class CaptureConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    code_capture: Optional[CodeCaptureConfiguration] = Field(default=UNSET, alias="CodeCapture")


class CaptureConfigurationDict(TypedDict):
    code_capture: NotRequired[CodeCaptureConfigurationDict]
