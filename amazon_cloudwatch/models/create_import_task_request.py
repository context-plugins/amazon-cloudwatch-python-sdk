from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_filter import ImportFilter, ImportFilterDict


class CreateImportTaskRequest(SdkBaseModel):
    import_source_arn: str = Field(alias="importSourceArn")
    """The ARN of the source to import from."""

    import_role_arn: str = Field(alias="importRoleArn")
    """The ARN of the IAM role that grants CloudWatch Logs permission to import from the CloudTrail Lake Event Data
    Store."""

    import_filter: Optional[ImportFilter] = Field(default=UNSET, alias="importFilter")


class CreateImportTaskRequestDict(TypedDict):
    import_source_arn: str
    import_role_arn: str
    import_filter: NotRequired[ImportFilterDict]
