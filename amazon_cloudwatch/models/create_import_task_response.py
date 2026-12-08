from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateImportTaskResponse(SdkBaseModel):
    import_id: Optional[str] = Field(default=UNSET, alias="importId")
    """A unique identifier for the import task."""

    import_destination_arn: Optional[str] = Field(default=UNSET, alias="importDestinationArn")
    """The ARN of the CloudWatch Logs log group created as the destination for the imported events."""

    creation_time: Optional[int] = Field(default=UNSET, alias="creationTime")
    """The timestamp when the import task was created, expressed as the number of milliseconds after Jan 1, 1970
    00:00:00 UTC."""


class CreateImportTaskResponseDict(TypedDict):
    import_id: NotRequired[str]
    import_destination_arn: NotRequired[str]
    creation_time: NotRequired[int]
