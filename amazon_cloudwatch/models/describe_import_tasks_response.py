from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_model import ImportModel, ImportModelDict


class DescribeImportTasksResponse(SdkBaseModel):
    imports: Optional[list[ImportModel]] = UNSET
    """The list of import tasks that match the request filters."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use when requesting the next set of results. Not present if there are no additional results to
    retrieve."""


class DescribeImportTasksResponseDict(TypedDict):
    imports: NotRequired[list[ImportModelDict]]
    next_token: NotRequired[str]
