from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_update_exclusion_windows_error import BatchUpdateExclusionWindowsError, BatchUpdateExclusionWindowsErrorDict


class BatchUpdateExclusionWindowsOutput(SdkBaseModel):
    slo_ids: list[str] = Field(alias="SloIds")
    """The list of SLO IDs that were successfully processed."""

    errors: list[BatchUpdateExclusionWindowsError] = Field(alias="Errors")
    """A list of errors that occurred while processing the request."""


class BatchUpdateExclusionWindowsOutputDict(TypedDict):
    slo_ids: list[str]
    errors: list[BatchUpdateExclusionWindowsErrorDict]
