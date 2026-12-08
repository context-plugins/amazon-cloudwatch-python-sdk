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
from .enums.provisioned_resource_cleanup_canary_request import ProvisionedResourceCleanupCanaryRequestOrStr
from .enums.resources_to_replicate_tag import ResourcesToReplicateTagOrStr
from .vpc_config_input import VpcConfigInput, VpcConfigInputDict


class CanaryRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name for this canary. Be sure to give it a descriptive name that distinguishes it from other canaries in your
    account. Do not include secrets or proprietary information in your canary names. The canary name makes up part of
    the canary ARN, and the ARN is included in outbound calls over the internet. For more information, see Security
    Considerations for Synthetics Canaries."""

    code: CanaryCodeInput = Field(alias="Code")
    artifact_s3_location: str = Field(alias="ArtifactS3Location")
    """The location in Amazon S3 where Synthetics stores artifacts from the test runs of this canary. Artifacts include
    the log file, screenshots, and HAR files. The name of the Amazon S3 bucket can't include a period (.)."""

    execution_role_arn: str = Field(alias="ExecutionRoleArn")
    """The ARN of the IAM role to be used to run the canary. This role must already exist, and must include
    lambda.amazonaws.com as a principal in the trust policy. The role must also have the following permissions:
    s3:PutObject s3:GetBucketLocation s3:ListAllMyBuckets cloudwatch:PutMetricData logs:CreateLogGroup
    logs:CreateLogStream logs:PutLogEvents"""

    schedule: CanaryScheduleInput = Field(alias="Schedule")
    run_config: Optional[CanaryRunConfigInput] = Field(default=UNSET, alias="RunConfig")
    success_retention_period_in_days: Optional[int] = Field(default=UNSET, alias="SuccessRetentionPeriodInDays")
    """The number of days to retain data about successful runs of this canary. If you omit this field, the default of 31
    days is used. The valid range is 1 to 455 days. This setting affects the range of information returned by
    GetCanaryRuns, as well as the range of information displayed in the Synthetics console."""

    failure_retention_period_in_days: Optional[int] = Field(default=UNSET, alias="FailureRetentionPeriodInDays")
    """The number of days to retain data about failed runs of this canary. If you omit this field, the default of 31
    days is used. The valid range is 1 to 455 days. This setting affects the range of information returned by
    GetCanaryRuns, as well as the range of information displayed in the Synthetics console."""

    runtime_version: str = Field(alias="RuntimeVersion")
    """Specifies the runtime version to use for the canary. For a list of valid runtime versions and more information
    about runtime versions, see Canary Runtime Versions."""

    vpc_config: Optional[VpcConfigInput] = Field(default=UNSET, alias="VpcConfig")
    resources_to_replicate_tags: Optional[list[ResourcesToReplicateTagOrStr]] = Field(
        default=UNSET, alias="ResourcesToReplicateTags"
    )
    """To have the tags that you apply to this canary also be applied to the Lambda function that the canary uses,
    specify this parameter with the value lambda-function. If you specify this parameter and don't specify any tags in
    the Tags parameter, the canary creation fails."""

    provisioned_resource_cleanup: Optional[ProvisionedResourceCleanupCanaryRequestOrStr] = Field(
        default=UNSET, alias="ProvisionedResourceCleanup"
    )
    """Specifies whether to also delete the Lambda functions and layers used by this canary when the canary is deleted.
    If you omit this parameter, the default of AUTOMATIC is used, which means that the Lambda functions and layers will
    be deleted when the canary is deleted. If the value of this parameter is OFF, then the value of the DeleteLambda
    parameter of the DeleteCanary operation determines whether the Lambda functions and layers will be deleted."""

    browser_configs: Optional[list[BrowserConfig]] = Field(default=UNSET, alias="BrowserConfigs")
    """CloudWatch Synthetics now supports multibrowser canaries for syn-nodejs-puppeteer-11.0 and
    syn-nodejs-playwright-3.0 runtimes. This feature allows you to run your canaries on both Firefox and Chrome
    browsers. To create a multibrowser canary, you need to specify the BrowserConfigs with a list of browsers you want
    to use. If not specified, browserConfigs defaults to Chrome."""

    add_replica_locations: Optional[list[AddReplicaLocationInput]] = Field(default=UNSET, alias="AddReplicaLocations")
    """A list of locations (Amazon Web Services Regions) to add as replicas for the canary. Each location specifies a
    Region and optional VPC configuration for the replica. You can add up to 50 replica locations."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """A list of key-value pairs to associate with the canary. You can associate as many as 50 tags with a canary. Tags
    can help you organize and categorize your resources. You can also use them to scope user permissions, by granting a
    user permission to access or change only the resources that have certain tag values. To have the tags that you apply
    to this canary also be applied to the Lambda function that the canary uses, specify this parameter with the value
    lambda-function."""

    artifact_config: Optional[ArtifactConfigInput] = Field(default=UNSET, alias="ArtifactConfig")
    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """The Amazon Resource Name (ARN) of the customer-managed AWS Key Management Service (AWS KMS) key used to encrypt
    the canary's AWS Lambda function environment variables at rest. If you don't specify a value, the service uses an
    AWS-managed key."""


class CanaryRequestDict(TypedDict):
    name: str
    code: CanaryCodeInputDict
    artifact_s3_location: str
    execution_role_arn: str
    schedule: CanaryScheduleInputDict
    run_config: NotRequired[CanaryRunConfigInputDict]
    success_retention_period_in_days: NotRequired[int]
    failure_retention_period_in_days: NotRequired[int]
    runtime_version: str
    vpc_config: NotRequired[VpcConfigInputDict]
    resources_to_replicate_tags: NotRequired[list[ResourcesToReplicateTagOrStr]]
    provisioned_resource_cleanup: NotRequired[ProvisionedResourceCleanupCanaryRequestOrStr]
    browser_configs: NotRequired[list[BrowserConfigDict]]
    add_replica_locations: NotRequired[list[AddReplicaLocationInputDict]]
    tags: NotRequired[dict[str, str]]
    artifact_config: NotRequired[ArtifactConfigInputDict]
    kms_key_arn: NotRequired[str]
