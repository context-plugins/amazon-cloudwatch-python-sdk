from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .artifact_config_output import ArtifactConfigOutput, ArtifactConfigOutputDict
from .browser_config import BrowserConfig, BrowserConfigDict
from .canary_code_output import CanaryCodeOutput, CanaryCodeOutputDict
from .canary_run_config_output import CanaryRunConfigOutput, CanaryRunConfigOutputDict
from .canary_schedule_output import CanaryScheduleOutput, CanaryScheduleOutputDict
from .canary_status import CanaryStatus, CanaryStatusDict
from .canary_timeline import CanaryTimeline, CanaryTimelineDict
from .dry_run_config_output import DryRunConfigOutput, DryRunConfigOutputDict
from .engine_config import EngineConfig, EngineConfigDict
from .enums.provisioned_resource_cleanup import ProvisionedResourceCleanupOrStr
from .multi_location_config import MultiLocationConfig, MultiLocationConfigDict
from .visual_reference_output import VisualReferenceOutput, VisualReferenceOutputDict
from .vpc_config_output import VpcConfigOutput, VpcConfigOutputDict


class Canary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique ID of this canary."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the canary."""

    code: Optional[CanaryCodeOutput] = Field(default=UNSET, alias="Code")
    execution_role_arn: Optional[str] = Field(default=UNSET, alias="ExecutionRoleArn")
    """The ARN of the IAM role used to run the canary. This role must include lambda.amazonaws.com as a principal in the
    trust policy."""

    schedule: Optional[CanaryScheduleOutput] = Field(default=UNSET, alias="Schedule")
    run_config: Optional[CanaryRunConfigOutput] = Field(default=UNSET, alias="RunConfig")
    success_retention_period_in_days: Optional[int] = Field(default=UNSET, alias="SuccessRetentionPeriodInDays")
    """The number of days to retain data about successful runs of this canary. This setting affects the range of
    information returned by GetCanaryRuns, as well as the range of information displayed in the Synthetics console."""

    failure_retention_period_in_days: Optional[int] = Field(default=UNSET, alias="FailureRetentionPeriodInDays")
    """The number of days to retain data about failed runs of this canary. This setting affects the range of information
    returned by GetCanaryRuns, as well as the range of information displayed in the Synthetics console."""

    status: Optional[CanaryStatus] = Field(default=UNSET, alias="Status")
    timeline: Optional[CanaryTimeline] = Field(default=UNSET, alias="Timeline")
    artifact_s3_location: Optional[str] = Field(default=UNSET, alias="ArtifactS3Location")
    """The location in Amazon S3 where Synthetics stores artifacts from the runs of this canary. Artifacts include the
    log file, screenshots, and HAR files."""

    engine_arn: Optional[str] = Field(default=UNSET, alias="EngineArn")
    """The ARN of the Lambda function that is used as your canary's engine. For more information about Lambda ARN
    format, see Resources and Conditions for Lambda Actions."""

    runtime_version: Optional[str] = Field(default=UNSET, alias="RuntimeVersion")
    """Specifies the runtime version to use for the canary. For more information about runtime versions, see Canary
    Runtime Versions."""

    vpc_config: Optional[VpcConfigOutput] = Field(default=UNSET, alias="VpcConfig")
    visual_reference: Optional[VisualReferenceOutput] = Field(default=UNSET, alias="VisualReference")
    provisioned_resource_cleanup: Optional[ProvisionedResourceCleanupOrStr] = Field(
        default=UNSET, alias="ProvisionedResourceCleanup"
    )
    """Specifies whether to also delete the Lambda functions and layers used by this canary when the canary is deleted.
    If it is AUTOMATIC, the Lambda functions and layers will be deleted when the canary is deleted. If the value of this
    parameter is OFF, then the value of the DeleteLambda parameter of the DeleteCanary operation determines whether the
    Lambda functions and layers will be deleted."""

    browser_configs: Optional[list[BrowserConfig]] = Field(default=UNSET, alias="BrowserConfigs")
    """A structure that specifies the browser type to use for a canary run. CloudWatch Synthetics supports running
    canaries on both CHROME and FIREFOX browsers. If not specified, browserConfigs defaults to Chrome."""

    engine_configs: Optional[list[EngineConfig]] = Field(default=UNSET, alias="EngineConfigs")
    """A list of engine configurations for the canary, one for each browser type that the canary is configured to run
    on. All runtime versions syn-nodejs-puppeteer-11.0 and above, and syn-nodejs-playwright-3.0 and above, use
    engineConfigs only. You can no longer use engineArn in these versions. Runtime versions older than
    syn-nodejs-puppeteer-11.0 and syn-nodejs-playwright-3.0 continue to support engineArn to ensure backward
    compatibility."""

    visual_references: Optional[list[VisualReferenceOutput]] = Field(default=UNSET, alias="VisualReferences")
    """A list of visual reference configurations for the canary, one for each browser type that the canary is configured
    to run on. Visual references are used for visual monitoring comparisons. syn-nodejs-puppeteer-11.0 and above, and
    syn-nodejs-playwright-3.0 and above, only supports visualReferences. visualReference field is not supported.
    Versions older than syn-nodejs-puppeteer-11.0 supports both visualReference and visualReferences for backward
    compatibility. It is recommended to use visualReferences for consistency and future compatibility."""

    multi_location_config: Optional[MultiLocationConfig] = Field(default=UNSET, alias="MultiLocationConfig")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The list of key-value pairs that are associated with the canary."""

    artifact_config: Optional[ArtifactConfigOutput] = Field(default=UNSET, alias="ArtifactConfig")
    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """The Amazon Resource Name (ARN) of the customer-managed AWS Key Management Service (AWS KMS) key used to encrypt
    the canary's AWS Lambda function environment variables at rest. If you don't specify a value, the service uses an
    AWS-managed key."""

    dry_run_config: Optional[DryRunConfigOutput] = Field(default=UNSET, alias="DryRunConfig")


class CanaryDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    code: NotRequired[CanaryCodeOutputDict]
    execution_role_arn: NotRequired[str]
    schedule: NotRequired[CanaryScheduleOutputDict]
    run_config: NotRequired[CanaryRunConfigOutputDict]
    success_retention_period_in_days: NotRequired[int]
    failure_retention_period_in_days: NotRequired[int]
    status: NotRequired[CanaryStatusDict]
    timeline: NotRequired[CanaryTimelineDict]
    artifact_s3_location: NotRequired[str]
    engine_arn: NotRequired[str]
    runtime_version: NotRequired[str]
    vpc_config: NotRequired[VpcConfigOutputDict]
    visual_reference: NotRequired[VisualReferenceOutputDict]
    provisioned_resource_cleanup: NotRequired[ProvisionedResourceCleanupOrStr]
    browser_configs: NotRequired[list[BrowserConfigDict]]
    engine_configs: NotRequired[list[EngineConfigDict]]
    visual_references: NotRequired[list[VisualReferenceOutputDict]]
    multi_location_config: NotRequired[MultiLocationConfigDict]
    tags: NotRequired[dict[str, str]]
    artifact_config: NotRequired[ArtifactConfigOutputDict]
    kms_key_arn: NotRequired[str]
    dry_run_config: NotRequired[DryRunConfigOutputDict]
