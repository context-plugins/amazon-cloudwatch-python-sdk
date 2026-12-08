from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.batch_import_status import BatchImportStatusOrStr


class DescribeImportTaskBatchesRequest(SdkBaseModel):
    import_id: str = Field(alias="importId")
    """The ID of the import task to get batch information for."""

    batch_import_status: Optional[list[BatchImportStatusOrStr]] = Field(default=UNSET, alias="batchImportStatus")
    """Optional filter to list import batches by their status. Accepts multiple status values: IN_PROGRESS, CANCELLED,
    COMPLETED and FAILED."""

    limit: Optional[int] = UNSET
    """The maximum number of import batches to return in the response. Default: 10"""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token for the next set of results."""


class DescribeImportTaskBatchesRequestDict(TypedDict):
    import_id: str
    batch_import_status: NotRequired[list[BatchImportStatusOrStr]]
    limit: NotRequired[int]
    next_token: NotRequired[str]
