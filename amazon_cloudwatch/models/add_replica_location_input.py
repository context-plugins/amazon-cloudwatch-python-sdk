from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_config_input import VpcConfigInput, VpcConfigInputDict


class AddReplicaLocationInput(SdkBaseModel):
    location: str = Field(alias="Location")
    """The Amazon Web Services Region where the canary replica should be created, for example us-east-1."""

    vpc_config: Optional[VpcConfigInput] = Field(default=UNSET, alias="VpcConfig")
    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """The Amazon Resource Name (ARN) of the customer-managed AWS Key Management Service (AWS KMS) key used to encrypt
    the canary replica's AWS Lambda function environment variables at rest. If you don't specify a value, the service
    uses an AWS-managed key."""


class AddReplicaLocationInputDict(TypedDict):
    location: str
    vpc_config: NotRequired[VpcConfigInputDict]
    kms_key_arn: NotRequired[str]
