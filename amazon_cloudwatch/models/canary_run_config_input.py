from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CanaryRunConfigInput(SdkBaseModel):
    timeout_in_seconds: Optional[int] = Field(default=UNSET, alias="TimeoutInSeconds")
    """How long the canary is allowed to run before it must stop. You can't set this time to be longer than the
    frequency of the runs of this canary. If you omit this field, the frequency of the canary is used as this value, up
    to a maximum of 14 minutes."""

    memory_in_mb: Optional[int] = Field(default=UNSET, alias="MemoryInMB")
    """The maximum amount of memory available to the canary while it is running, in MB. This value must be a multiple of
    64."""

    active_tracing: Optional[bool] = Field(default=UNSET, alias="ActiveTracing")
    """Specifies whether this canary is to use active X-Ray tracing when it runs. Active tracing enables this canary run
    to be displayed in the ServiceLens and X-Ray service maps even if the canary does not hit an endpoint that has X-Ray
    tracing enabled. Using X-Ray tracing incurs charges. For more information, see Canaries and X-Ray tracing. You can
    enable active tracing only for canaries that use version syn-nodejs-2.0 or later for their canary runtime."""

    environment_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="EnvironmentVariables")
    """Specifies the keys and values to use for any environment variables used in the canary script. Use the following
    format: { "key1" : "value1", "key2" : "value2", ...} Keys must start with a letter and be at least two characters.
    The total size of your environment variables cannot exceed 4 KB. You can't specify any Lambda reserved environment
    variables as the keys for your environment variables. For more information about reserved keys, see Runtime
    environment variables. Environment variable keys and values are encrypted at rest using Amazon Web Services owned
    KMS keys. However, the environment v"""

    ephemeral_storage: Optional[int] = Field(default=UNSET, alias="EphemeralStorage")
    """Specifies the amount of ephemeral storage (in MB) to allocate for the canary run during execution. This temporary
    storage is used for storing canary run artifacts (which are uploaded to an Amazon S3 bucket at the end of the run),
    and any canary browser operations. This temporary storage is cleared after the run is completed. Default storage
    value is 1024 MB."""


class CanaryRunConfigInputDict(TypedDict):
    timeout_in_seconds: NotRequired[int]
    memory_in_mb: NotRequired[int]
    active_tracing: NotRequired[bool]
    environment_variables: NotRequired[dict[str, str]]
    ephemeral_storage: NotRequired[int]
