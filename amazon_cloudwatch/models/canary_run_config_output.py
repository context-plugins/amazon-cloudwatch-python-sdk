from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CanaryRunConfigOutput(SdkBaseModel):
    timeout_in_seconds: Optional[int] = Field(default=UNSET, alias="TimeoutInSeconds")
    """How long the canary is allowed to run before it must stop."""

    memory_in_mb: Optional[int] = Field(default=UNSET, alias="MemoryInMB")
    """The maximum amount of memory available to the canary while it is running, in MB. This value must be a multiple of
    64."""

    active_tracing: Optional[bool] = Field(default=UNSET, alias="ActiveTracing")
    """Displays whether this canary run used active X-Ray tracing."""

    ephemeral_storage: Optional[int] = Field(default=UNSET, alias="EphemeralStorage")
    """Specifies the amount of ephemeral storage (in MB) to allocate for the canary run during execution. This temporary
    storage is used for storing canary run artifacts (which are uploaded to an Amazon S3 bucket at the end of the run),
    and any canary browser operations. This temporary storage is cleared after the run is completed. Default storage
    value is 1024 MB."""


class CanaryRunConfigOutputDict(TypedDict):
    timeout_in_seconds: NotRequired[int]
    memory_in_mb: NotRequired[int]
    active_tracing: NotRequired[bool]
    ephemeral_storage: NotRequired[int]
