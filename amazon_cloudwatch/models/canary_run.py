from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .canary_dry_run_config_output import CanaryDryRunConfigOutput, CanaryDryRunConfigOutputDict
from .canary_run_status import CanaryRunStatus, CanaryRunStatusDict
from .canary_run_timeline import CanaryRunTimeline, CanaryRunTimelineDict
from .enums.browser_type_canary_run import BrowserTypeCanaryRunOrStr


class CanaryRun(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """A unique ID that identifies this canary run."""

    scheduled_run_id: Optional[str] = Field(default=UNSET, alias="ScheduledRunId")
    """The ID of the scheduled canary run."""

    retry_attempt: Optional[int] = Field(default=UNSET, alias="RetryAttempt")
    """The count in number of the retry attempt."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the canary."""

    status: Optional[CanaryRunStatus] = Field(default=UNSET, alias="Status")
    timeline: Optional[CanaryRunTimeline] = Field(default=UNSET, alias="Timeline")
    artifact_s3_location: Optional[str] = Field(default=UNSET, alias="ArtifactS3Location")
    """The location where the canary stored artifacts from the run. Artifacts include the log file, screenshots, and HAR
    files."""

    dry_run_config: Optional[CanaryDryRunConfigOutput] = Field(default=UNSET, alias="DryRunConfig")
    browser_type: Optional[BrowserTypeCanaryRunOrStr] = Field(default=UNSET, alias="BrowserType")
    """The browser type associated with this canary run."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The Amazon Web Services Region where this canary run was executed."""


class CanaryRunDict(TypedDict):
    id: NotRequired[str]
    scheduled_run_id: NotRequired[str]
    retry_attempt: NotRequired[int]
    name: NotRequired[str]
    status: NotRequired[CanaryRunStatusDict]
    timeline: NotRequired[CanaryRunTimelineDict]
    artifact_s3_location: NotRequired[str]
    dry_run_config: NotRequired[CanaryDryRunConfigOutputDict]
    browser_type: NotRequired[BrowserTypeCanaryRunOrStr]
    location: NotRequired[str]
