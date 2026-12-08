from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DryRunConfigOutput(SdkBaseModel):
    dry_run_id: Optional[str] = Field(default=UNSET, alias="DryRunId")
    """The DryRunId associated with an existing canary’s dry run. You can use this DryRunId to retrieve information
    about the dry run."""

    last_dry_run_execution_status: Optional[str] = Field(default=UNSET, alias="LastDryRunExecutionStatus")
    """Returns the last execution status for a canary's dry run."""


class DryRunConfigOutputDict(TypedDict):
    dry_run_id: NotRequired[str]
    last_dry_run_execution_status: NotRequired[str]
