from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CancelImportTaskRequest(SdkBaseModel):
    import_id: str = Field(alias="importId")
    """The ID of the import task to cancel."""


class CancelImportTaskRequestDict(TypedDict):
    import_id: str
