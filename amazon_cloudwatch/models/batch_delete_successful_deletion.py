from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchDeleteSuccessfulDeletion(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """ARN of the deleted configuration (populated only when deleting by ARN list)."""

    signal_type: Optional[str] = Field(default=UNSET, alias="SignalType")
    """Signal type of the deleted configuration (populated only when deleting by scope)."""

    location_hash: Optional[str] = Field(default=UNSET, alias="LocationHash")
    """Location hash of the deleted configuration (populated only when deleting by scope)."""


class BatchDeleteSuccessfulDeletionDict(TypedDict):
    resource_arn: NotRequired[str]
    signal_type: NotRequired[str]
    location_hash: NotRequired[str]
