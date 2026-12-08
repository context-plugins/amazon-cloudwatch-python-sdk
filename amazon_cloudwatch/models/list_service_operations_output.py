from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_operation import ServiceOperation, ServiceOperationDict


class ListServiceOperationsOutput(SdkBaseModel):
    start_time: str = Field(alias="StartTime")
    """The start of the time period that the returned information applies to. When used in a raw HTTP Query API, it is
    formatted as be epoch time in seconds. For example: 1698778057 This displays the time that Application Signals used
    for the request. It might not match your request exactly, because it was rounded to the nearest hour."""

    end_time: str = Field(alias="EndTime")
    """The end of the time period that the returned information applies to. When used in a raw HTTP Query API, it is
    formatted as be epoch time in seconds. For example: 1698778057 This displays the time that Application Signals used
    for the request. It might not match your request exactly, because it was rounded to the nearest hour."""

    service_operations: list[ServiceOperation] = Field(alias="ServiceOperations")
    """An array of structures that each contain information about one operation of this service."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Include this value in your next use of this API to get next set of service operations."""


class ListServiceOperationsOutputDict(TypedDict):
    start_time: str
    end_time: str
    service_operations: list[ServiceOperationDict]
    next_token: NotRequired[str]
