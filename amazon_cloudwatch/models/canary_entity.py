from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CanaryEntity(SdkBaseModel):
    canary_name: str = Field(alias="CanaryName")
    """The name of the CloudWatch Synthetics canary."""


class CanaryEntityDict(TypedDict):
    canary_name: str
