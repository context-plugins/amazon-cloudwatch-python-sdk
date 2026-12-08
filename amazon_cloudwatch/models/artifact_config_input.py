from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_encryption_config import S3EncryptionConfig, S3EncryptionConfigDict


class ArtifactConfigInput(SdkBaseModel):
    s3_encryption: Optional[S3EncryptionConfig] = Field(default=UNSET, alias="S3Encryption")


class ArtifactConfigInputDict(TypedDict):
    s3_encryption: NotRequired[S3EncryptionConfigDict]
