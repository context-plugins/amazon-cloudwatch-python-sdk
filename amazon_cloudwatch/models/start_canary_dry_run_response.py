from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dry_run_config_output import DryRunConfigOutput, DryRunConfigOutputDict


class StartCanaryDryRunResponse(SdkBaseModel):
    dry_run_config: Optional[DryRunConfigOutput] = Field(default=UNSET, alias="DryRunConfig")


class StartCanaryDryRunResponseDict(TypedDict):
    dry_run_config: NotRequired[DryRunConfigOutputDict]
