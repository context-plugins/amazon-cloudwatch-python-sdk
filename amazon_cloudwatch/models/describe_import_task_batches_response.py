from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_batch import ImportBatch, ImportBatchDict


class DescribeImportTaskBatchesResponse(SdkBaseModel):
    import_source_arn: Optional[str] = Field(default=UNSET, alias="importSourceArn")
    """The ARN of the source being imported from."""

    import_id: Optional[str] = Field(default=UNSET, alias="importId")
    """The ID of the import task."""

    import_batches: Optional[list[ImportBatch]] = Field(default=UNSET, alias="importBatches")
    """The list of import batches that match the request filters."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use when requesting the next set of results. Not present if there are no additional results to
    retrieve."""


class DescribeImportTaskBatchesResponseDict(TypedDict):
    import_source_arn: NotRequired[str]
    import_id: NotRequired[str]
    import_batches: NotRequired[list[ImportBatchDict]]
    next_token: NotRequired[str]
