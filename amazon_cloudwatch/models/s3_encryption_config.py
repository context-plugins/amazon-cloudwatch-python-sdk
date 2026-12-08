from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.encryption_mode import EncryptionModeOrStr


class S3EncryptionConfig(SdkBaseModel):
    encryption_mode: Optional[EncryptionModeOrStr] = Field(default=UNSET, alias="EncryptionMode")
    """The encryption method to use for artifacts created by this canary. Specify SSE_S3 to use server-side encryption
    (SSE) with an Amazon S3-managed key. Specify SSE-KMS to use server-side encryption with a customer-managed KMS key.
    If you omit this parameter, an Amazon Web Services-managed KMS key is used."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """The ARN of the customer-managed KMS key to use, if you specify SSE-KMS for EncryptionMode"""


class S3EncryptionConfigDict(TypedDict):
    encryption_mode: NotRequired[EncryptionModeOrStr]
    kms_key_arn: NotRequired[str]
