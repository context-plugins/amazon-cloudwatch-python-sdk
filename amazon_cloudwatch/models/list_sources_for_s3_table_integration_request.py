from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListSourcesForS3TableIntegrationRequest(SdkBaseModel):
    integration_arn: str = Field(alias="integrationArn")
    """The Amazon Resource Name (ARN) of the S3 Table Integration to list associations for."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of associations to return in a single call. Valid range is 1 to 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListSourcesForS3TableIntegrationRequestDict(TypedDict):
    integration_arn: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
