from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportStatistics(SdkBaseModel):
    bytes_imported: Optional[int] = Field(default=UNSET, alias="bytesImported")
    """The total number of bytes that have been imported to the managed log group."""


class ImportStatisticsDict(TypedDict):
    bytes_imported: NotRequired[int]
