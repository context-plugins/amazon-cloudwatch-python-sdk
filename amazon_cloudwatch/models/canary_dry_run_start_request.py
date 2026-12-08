from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .artifact_config_input import ArtifactConfigInput, ArtifactConfigInputDict
from .browser_config import BrowserConfig, BrowserConfigDict
from .canary_code_input import CanaryCodeInput, CanaryCodeInputDict
from .canary_run_config_input import CanaryRunConfigInput, CanaryRunConfigInputDict
from .enums.provisioned_resource_cleanup_canary_dry_run_start_request import (
    ProvisionedResourceCleanupCanaryDryRunStartRequestOrStr,
)
from .visual_reference_input import VisualReferenceInput, VisualReferenceInputDict
from .vpc_config_input import VpcConfigInput, VpcConfigInputDict


class CanaryDryRunStartRequest(SdkBaseModel):
    code: Optional[CanaryCodeInput] = Field(default=UNSET, alias="Code")
    runtime_version: Optional[str] = Field(default=UNSET, alias="RuntimeVersion")
    """Specifies the runtime version to use for the canary. For a list of valid runtime versions and for more
    information about runtime versions, see Canary Runtime Versions."""

    run_config: Optional[CanaryRunConfigInput] = Field(default=UNSET, alias="RunConfig")
    vpc_config: Optional[VpcConfigInput] = Field(default=UNSET, alias="VpcConfig")
    execution_role_arn: Optional[str] = Field(default=UNSET, alias="ExecutionRoleArn")
    """The ARN of the IAM role to be used to run the canary. This role must already exist, and must include
    lambda.amazonaws.com as a principal in the trust policy. The role must also have the following permissions:"""

    success_retention_period_in_days: Optional[int] = Field(default=UNSET, alias="SuccessRetentionPeriodInDays")
    """The number of days to retain data about successful runs of this canary. If you omit this field, the default of 31
    days is used. The valid range is 1 to 455 days. This setting affects the range of information returned by
    GetCanaryRuns, as well as the range of information displayed in the Synthetics console."""

    failure_retention_period_in_days: Optional[int] = Field(default=UNSET, alias="FailureRetentionPeriodInDays")
    """The number of days to retain data about failed runs of this canary. If you omit this field, the default of 31
    days is used. The valid range is 1 to 455 days. This setting affects the range of information returned by
    GetCanaryRuns, as well as the range of information displayed in the Synthetics console."""

    visual_reference: Optional[VisualReferenceInput] = Field(default=UNSET, alias="VisualReference")
    artifact_s3_location: Optional[str] = Field(default=UNSET, alias="ArtifactS3Location")
    """The location in Amazon S3 where Synthetics stores artifacts from the test runs of this canary. Artifacts include
    the log file, screenshots, and HAR files. The name of the Amazon S3 bucket can't include a period (.)."""

    artifact_config: Optional[ArtifactConfigInput] = Field(default=UNSET, alias="ArtifactConfig")
    provisioned_resource_cleanup: Optional[ProvisionedResourceCleanupCanaryDryRunStartRequestOrStr] = Field(
        default=UNSET, alias="ProvisionedResourceCleanup"
    )
    """Specifies whether to also delete the Lambda functions and layers used by this canary when the canary is deleted.
    If you omit this parameter, the default of AUTOMATIC is used, which means that the Lambda functions and layers will
    be deleted when the canary is deleted. If the value of this parameter is OFF, then the value of the DeleteLambda
    parameter of the DeleteCanary operation determines whether the Lambda functions and layers will be deleted."""

    browser_configs: Optional[list[BrowserConfig]] = Field(default=UNSET, alias="BrowserConfigs")
    """A structure that specifies the browser type to use for a canary run. CloudWatch Synthetics supports running
    canaries on both CHROME and FIREFOX browsers. If not specified, browserConfigs defaults to Chrome."""

    visual_references: Optional[list[VisualReferenceInput]] = Field(default=UNSET, alias="VisualReferences")
    """A list of visual reference configurations for the canary, one for each browser type that the canary is configured
    to run on. Visual references are used for visual monitoring comparisons. syn-nodejs-puppeteer-11.0 and above, and
    syn-nodejs-playwright-3.0 and above, only supports visualReferences. visualReference field is not supported.
    Versions older than syn-nodejs-puppeteer-11.0 supports both visualReference and visualReferences for backward
    compatibility. It is recommended to use visualReferences for consistency and future compatibility."""


class CanaryDryRunStartRequestDict(TypedDict):
    code: NotRequired[CanaryCodeInputDict]
    runtime_version: NotRequired[str]
    run_config: NotRequired[CanaryRunConfigInputDict]
    vpc_config: NotRequired[VpcConfigInputDict]
    execution_role_arn: NotRequired[str]
    success_retention_period_in_days: NotRequired[int]
    failure_retention_period_in_days: NotRequired[int]
    visual_reference: NotRequired[VisualReferenceInputDict]
    artifact_s3_location: NotRequired[str]
    artifact_config: NotRequired[ArtifactConfigInputDict]
    provisioned_resource_cleanup: NotRequired[ProvisionedResourceCleanupCanaryDryRunStartRequestOrStr]
    browser_configs: NotRequired[list[BrowserConfigDict]]
    visual_references: NotRequired[list[VisualReferenceInputDict]]
