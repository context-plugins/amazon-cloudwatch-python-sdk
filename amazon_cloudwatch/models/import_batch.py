from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_cloud_watch_operations_api import StatusAmazonCloudWatchOperationsApiOrStr


class ImportBatch(SdkBaseModel):
    batch_id: str = Field(alias="batchId")
    """The unique identifier of the import batch."""

    status: StatusAmazonCloudWatchOperationsApiOrStr
    """The current status of the import batch. Valid values are IN_PROGRESS, CANCELLED, COMPLETED and FAILED."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message if the batch failed to import. Only present when status is FAILED."""


class ImportBatchDict(TypedDict):
    batch_id: str
    status: StatusAmazonCloudWatchOperationsApiOrStr
    error_message: NotRequired[str]
