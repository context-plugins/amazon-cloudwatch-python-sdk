from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.destination_type import DestinationTypeOrStr
from .enums.status_scheduled_query_destination import StatusScheduledQueryDestinationOrStr


class ScheduledQueryDestination(SdkBaseModel):
    destination_type: Optional[DestinationTypeOrStr] = Field(default=UNSET, alias="destinationType")
    """The type of destination for query results."""

    destination_identifier: Optional[str] = Field(default=UNSET, alias="destinationIdentifier")
    """The identifier for the destination where results are delivered."""

    status: Optional[StatusScheduledQueryDestinationOrStr] = UNSET
    """The processing status of the destination delivery."""

    processed_identifier: Optional[str] = Field(default=UNSET, alias="processedIdentifier")
    """The identifier of the processed result at the destination."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """Error message if destination processing failed."""


class ScheduledQueryDestinationDict(TypedDict):
    destination_type: NotRequired[DestinationTypeOrStr]
    destination_identifier: NotRequired[str]
    status: NotRequired[StatusScheduledQueryDestinationOrStr]
    processed_identifier: NotRequired[str]
    error_message: NotRequired[str]
