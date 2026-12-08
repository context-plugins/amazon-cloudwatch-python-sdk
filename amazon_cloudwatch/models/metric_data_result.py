from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_code import StatusCodeOrStr
from .message_data import MessageData, MessageDataDict


class MetricDataResult(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The short name you specified to represent this metric."""

    label: Optional[str] = Field(default=UNSET, alias="Label")
    """The human-readable label associated with the data."""

    timestamps: Optional[list[RFC3339DateTime]] = Field(default=UNSET, alias="Timestamps")
    """The timestamps for the data points, formatted in Unix timestamp format. The number of timestamps always matches
    the number of values and the value for Timestamps[x] is Values[x]."""

    values: Optional[list[float]] = Field(default=UNSET, alias="Values")
    """The data points for the metric corresponding to Timestamps. The number of values always matches the number of
    timestamps and the timestamp for Values[x] is Timestamps[x]."""

    status_code: Optional[StatusCodeOrStr] = Field(default=UNSET, alias="StatusCode")
    """The status of the returned data. Complete indicates that all data points in the requested time range were
    returned. PartialData means that an incomplete set of data points were returned. You can use the NextToken value
    that was returned and repeat your request to get more data points. NextToken is not returned if you are performing a
    math expression. InternalError indicates that an error occurred. Retry your request using NextToken, if present."""

    messages: Optional[list[MessageData]] = Field(default=UNSET, alias="Messages")
    """A list of messages with additional information about the data returned."""


class MetricDataResultDict(TypedDict):
    id: NotRequired[str]
    label: NotRequired[str]
    timestamps: NotRequired[list[RFC3339DateTime]]
    values: NotRequired[list[float]]
    status_code: NotRequired[StatusCodeOrStr]
    messages: NotRequired[list[MessageDataDict]]
