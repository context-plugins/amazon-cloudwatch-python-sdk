from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteTransformerRequest(SdkBaseModel):
    log_group_identifier: str = Field(alias="logGroupIdentifier")
    """Specify either the name or ARN of the log group to delete the transformer for. If the log group is in a source
    account and you are using a monitoring account, you must use the log group ARN."""


class DeleteTransformerRequestDict(TypedDict):
    log_group_identifier: str
