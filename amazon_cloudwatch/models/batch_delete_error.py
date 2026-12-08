from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.code_amazon_cloud_watch_operations_api import CodeAmazonCloudWatchOperationsApiOrStr


class BatchDeleteError(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """ARN of the configuration that failed to delete."""

    code: CodeAmazonCloudWatchOperationsApiOrStr = Field(alias="Code")
    """Error code indicating the type of failure."""

    message: str = Field(alias="Message")
    """Descriptive error message."""


class BatchDeleteErrorDict(TypedDict):
    resource_arn: str
    code: CodeAmazonCloudWatchOperationsApiOrStr
    message: str
