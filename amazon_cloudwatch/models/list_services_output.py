from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_summary import ServiceSummary, ServiceSummaryDict


class ListServicesOutput(SdkBaseModel):
    start_time: str = Field(alias="StartTime")
    """The start of the time period that the returned information applies to. When used in a raw HTTP Query API, it is
    formatted as be epoch time in seconds. For example: 1698778057 This displays the time that Application Signals used
    for the request. It might not match your request exactly, because it was rounded to the nearest hour."""

    end_time: str = Field(alias="EndTime")
    """The end of the time period that the returned information applies to. When used in a raw HTTP Query API, it is
    formatted as be epoch time in seconds. For example: 1698778057 This displays the time that Application Signals used
    for the request. It might not match your request exactly, because it was rounded to the nearest hour."""

    service_summaries: list[ServiceSummary] = Field(alias="ServiceSummaries")
    """An array of structures, where each structure contains some information about a service. To get complete
    information about a service, use GetService."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Include this value in your next use of this API to get next set of services."""


class ListServicesOutputDict(TypedDict):
    start_time: str
    end_time: str
    service_summaries: list[ServiceSummaryDict]
    next_token: NotRequired[str]
