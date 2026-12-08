from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Config(SdkBaseModel):
    bucket_name: Optional[str] = Field(default=UNSET, alias="BucketName")
    """The Amazon S3 bucket name."""

    bucket_prefix: Optional[str] = Field(default=UNSET, alias="BucketPrefix")
    """The Amazon S3 bucket prefix."""

    log_delivery_status: Optional[str] = Field(default=UNSET, alias="LogDeliveryStatus")
    """The status of publishing Internet Monitor internet measurements to an Amazon S3 bucket."""


class S3ConfigDict(TypedDict):
    bucket_name: NotRequired[str]
    bucket_prefix: NotRequired[str]
    log_delivery_status: NotRequired[str]
