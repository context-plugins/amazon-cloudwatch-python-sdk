from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .add_replica_location_input import AddReplicaLocationInput, AddReplicaLocationInputDict
from .artifact_config_input import ArtifactConfigInput, ArtifactConfigInputDict
from .browser_config import BrowserConfig, BrowserConfigDict
from .canary_code_input import CanaryCodeInput, CanaryCodeInputDict
from .canary_run_config_input import CanaryRunConfigInput, CanaryRunConfigInputDict
from .canary_schedule_input import CanaryScheduleInput, CanaryScheduleInputDict
from .enums.provisioned_resource_cleanup_canary_request_update_canary import (
    ProvisionedResourceCleanupCanaryRequestUpdateCanaryOrStr,
)
from .visual_reference_input import VisualReferenceInput, VisualReferenceInputDict
from .vpc_config_input import VpcConfigInput, VpcConfigInputDict


class CanaryRequestUpdateCanary(SdkBaseModel):
    code: Optional[CanaryCodeInput] = Field(default=UNSET, alias="Code")
    execution_role_arn: Optional[str] = Field(default=UNSET, alias="ExecutionRoleArn")
    """The ARN of the IAM role to be used to run the canary. This role must already exist, and must include
    lambda.amazonaws.com as a principal in the trust policy. The role must also have the following permissions:
    s3:PutObject s3:GetBucketLocation s3:ListAllMyBuckets cloudwatch:PutMetricData logs:CreateLogGroup
    logs:CreateLogStream logs:CreateLogStream"""

    runtime_version: Optional[str] = Field(default=UNSET, alias="RuntimeVersion")
    """Specifies the runtime version to use for the canary. For a list of valid runtime versions and for more
    information about runtime versions, see Canary Runtime Versions."""

    schedule: Optional[CanaryScheduleInput] = Field(default=UNSET, alias="Schedule")
    run_config: Optional[CanaryRunConfigInput] = Field(default=UNSET, alias="RunConfig")
    success_retention_period_in_days: Optional[int] = Field(default=UNSET, alias="SuccessRetentionPeriodInDays")
    """The number of days to retain data about successful runs of this canary. This setting affects the range of
    information returned by GetCanaryRuns, as well as the range of information displayed in the Synthetics console."""

    failure_retention_period_in_days: Optional[int] = Field(default=UNSET, alias="FailureRetentionPeriodInDays")
    """The number of days to retain data about failed runs of this canary. This setting affects the range of information
    returned by GetCanaryRuns, as well as the range of information displayed in the Synthetics console."""

    vpc_config: Optional[VpcConfigInput] = Field(default=UNSET, alias="VpcConfig")
    visual_reference: Optional[VisualReferenceInput] = Field(default=UNSET, alias="VisualReference")
    artifact_s3_location: Optional[str] = Field(default=UNSET, alias="ArtifactS3Location")
    """The location in Amazon S3 where Synthetics stores artifacts from the test runs of this canary. Artifacts include
    the log file, screenshots, and HAR files. The name of the Amazon S3 bucket can't include a period (.)."""

    artifact_config: Optional[ArtifactConfigInput] = Field(default=UNSET, alias="ArtifactConfig")
    provisioned_resource_cleanup: Optional[ProvisionedResourceCleanupCanaryRequestUpdateCanaryOrStr] = Field(
        default=UNSET, alias="ProvisionedResourceCleanup"
    )
    """Specifies whether to also delete the Lambda functions and layers used by this canary when the canary is deleted.
    If the value of this parameter is OFF, then the value of the DeleteLambda parameter of the DeleteCanary operation
    determines whether the Lambda functions and layers will be deleted."""

    dry_run_id: Optional[str] = Field(default=UNSET, alias="DryRunId")
    """Update the existing canary using the updated configurations from the DryRun associated with the DryRunId. When
    you use the dryRunId field when updating a canary, the only other field you can provide is the Schedule. Adding any
    other field will thrown an exception."""

    visual_references: Optional[list[VisualReferenceInput]] = Field(default=UNSET, alias="VisualReferences")
    """A list of visual reference configurations for the canary, one for each browser type that the canary is configured
    to run on. Visual references are used for visual monitoring comparisons. syn-nodejs-puppeteer-11.0 and above, and
    syn-nodejs-playwright-3.0 and above, only supports visualReferences. visualReference field is not supported.
    Versions older than syn-nodejs-puppeteer-11.0 supports both visualReference and visualReferences for backward
    compatibility. It is recommended to use visualReferences for consistency and future compatibility. For multibrowser
    visual monitoring, you can update the"""

    browser_configs: Optional[list[BrowserConfig]] = Field(default=UNSET, alias="BrowserConfigs")
    """A structure that specifies the browser type to use for a canary run. CloudWatch Synthetics supports running
    canaries on both CHROME and FIREFOX browsers. If not specified, browserConfigs defaults to Chrome."""

    add_replica_locations: Optional[list[AddReplicaLocationInput]] = Field(default=UNSET, alias="AddReplicaLocations")
    """A list of locations (Amazon Web Services Regions) to add as replicas for the canary. Each location specifies a
    Region and optional VPC configuration for the replica. You can add up to 50 replica locations."""

    remove_replica_locations: Optional[list[str]] = Field(default=UNSET, alias="RemoveReplicaLocations")
    """A list of locations (Amazon Web Services Regions) to remove as replicas for the canary. You must specify at least
    one location to remove. All replicas can be removed in a single API call and you cannot remove the primary
    location."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """The Amazon Resource Name (ARN) of the customer-managed AWS Key Management Service (AWS KMS) key used to encrypt
    the canary's AWS Lambda function environment variables at rest. If you don't specify a value, the service uses an
    AWS-managed key. If you omit this parameter, the service retains the existing value. To revert to the AWS-managed
    key, set this parameter to an empty string."""


class CanaryRequestUpdateCanaryDict(TypedDict):
    code: NotRequired[CanaryCodeInputDict]
    execution_role_arn: NotRequired[str]
    runtime_version: NotRequired[str]
    schedule: NotRequired[CanaryScheduleInputDict]
    run_config: NotRequired[CanaryRunConfigInputDict]
    success_retention_period_in_days: NotRequired[int]
    failure_retention_period_in_days: NotRequired[int]
    vpc_config: NotRequired[VpcConfigInputDict]
    visual_reference: NotRequired[VisualReferenceInputDict]
    artifact_s3_location: NotRequired[str]
    artifact_config: NotRequired[ArtifactConfigInputDict]
    provisioned_resource_cleanup: NotRequired[ProvisionedResourceCleanupCanaryRequestUpdateCanaryOrStr]
    dry_run_id: NotRequired[str]
    visual_references: NotRequired[list[VisualReferenceInputDict]]
    browser_configs: NotRequired[list[BrowserConfigDict]]
    add_replica_locations: NotRequired[list[AddReplicaLocationInputDict]]
    remove_replica_locations: NotRequired[list[str]]
    kms_key_arn: NotRequired[str]
