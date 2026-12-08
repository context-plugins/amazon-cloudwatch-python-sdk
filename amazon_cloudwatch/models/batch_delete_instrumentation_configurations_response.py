from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_delete_error import BatchDeleteError, BatchDeleteErrorDict
from .batch_delete_successful_deletion import BatchDeleteSuccessfulDeletion, BatchDeleteSuccessfulDeletionDict


class BatchDeleteInstrumentationConfigurationsResponse(SdkBaseModel):
    deleted_count: int = Field(alias="DeletedCount")
    """Number of configurations successfully deleted. When deleting by scope, this is the total count of deleted items.
    When deleting by ARN list, this equals the length of SuccessfulDeletions."""

    successful_deletions: list[BatchDeleteSuccessfulDeletion] = Field(alias="SuccessfulDeletions")
    """List of successfully deleted configurations. Deleting by scope populates SignalType and LocationHash per item.
    Deleting by ARN list populates ResourceArn per item."""

    errors: list[BatchDeleteError] = Field(alias="Errors")
    """List of configurations that failed to delete."""


class BatchDeleteInstrumentationConfigurationsResponseDict(TypedDict):
    deleted_count: int
    successful_deletions: list[BatchDeleteSuccessfulDeletionDict]
    errors: list[BatchDeleteErrorDict]
