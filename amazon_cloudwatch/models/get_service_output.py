from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service import Service, ServiceDict


class GetServiceOutput(SdkBaseModel):
    service: Service = Field(alias="Service")
    start_time: str = Field(alias="StartTime")
    """The start time of the data included in the response. In a raw HTTP Query API, it is formatted as be epoch time in
    seconds. For example: 1698778057. This displays the time that Application Signals used for the request. It might not
    match your request exactly, because it was rounded to the nearest hour."""

    end_time: str = Field(alias="EndTime")
    """The end time of the data included in the response. In a raw HTTP Query API, it is formatted as be epoch time in
    seconds. For example: 1698778057. This displays the time that Application Signals used for the request. It might not
    match your request exactly, because it was rounded to the nearest hour."""

    log_group_references: Optional[list[str]] = Field(default=UNSET, alias="LogGroupReferences")
    """An array of string-to-string maps that each contain information about one log group associated with this service.
    Each string-to-string map includes the following fields: "Type": "AWS::Resource" "ResourceType":
    "AWS::Logs::LogGroup" "Identifier": "name-of-log-group"
    """


class GetServiceOutputDict(TypedDict):
    service: ServiceDict
    start_time: str
    end_time: str
    log_group_references: NotRequired[list[str]]
