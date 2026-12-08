from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_delete_by_resource_arns import BatchDeleteByResourceArns, BatchDeleteByResourceArnsDict
from .batch_delete_scope import BatchDeleteScope, BatchDeleteScopeDict


class BatchDeleteDeletionTarget(SdkBaseModel):
    """Exactly one member is set."""

    scope: Optional[BatchDeleteScope] = Field(default=UNSET, alias="Scope")
    resource_arns: Optional[BatchDeleteByResourceArns] = Field(default=UNSET, alias="ResourceArns")


class BatchDeleteDeletionTargetDict(TypedDict):
    scope: NotRequired[BatchDeleteScopeDict]
    resource_arns: NotRequired[BatchDeleteByResourceArnsDict]
