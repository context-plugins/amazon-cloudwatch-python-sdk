from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_delete_deletion_target import BatchDeleteDeletionTarget, BatchDeleteDeletionTargetDict


class BatchDeleteInstrumentationConfigurationsRequest(SdkBaseModel):
    deletion_target: BatchDeleteDeletionTarget = Field(alias="DeletionTarget")
    """Exactly one member is set."""


class BatchDeleteInstrumentationConfigurationsRequestDict(TypedDict):
    deletion_target: BatchDeleteDeletionTargetDict
