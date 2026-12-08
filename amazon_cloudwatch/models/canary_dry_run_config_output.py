from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CanaryDryRunConfigOutput(SdkBaseModel):
    dry_run_id: Optional[str] = Field(default=UNSET, alias="DryRunId")
    """The DryRunId associated with an existing canary’s dry run. You can use this DryRunId to retrieve information
    about the dry run."""


class CanaryDryRunConfigOutputDict(TypedDict):
    dry_run_id: NotRequired[str]
