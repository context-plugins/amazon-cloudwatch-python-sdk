from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EventsRequest(SdkBaseModel):
    entity: dict[str, str] = Field(alias="Entity")
    """The entity for which to retrieve change events. This specifies the service, resource, or other entity whose event
    history you want to examine. This is a string-to-string map. It can include the following fields. Type designates
    the type of object this is. ResourceType specifies the type of the resource. This field is used only when the value
    of the Type field is Resource or AWS::Resource. Name specifies the name of the object. This is used only if the
    value of the Type field is Service, RemoteService, or AWS::Service. Identifier identifies the resource objects of
    this resource. This is used on"""

    start_time: str = Field(alias="StartTime")
    """The start of the time period to retrieve change events for. When used in a raw HTTP Query API, it is formatted as
    epoch time in seconds. For example: 1698778057"""

    end_time: str = Field(alias="EndTime")
    """The end of the time period to retrieve change events for. When used in a raw HTTP Query API, it is formatted as
    epoch time in seconds. For example: 1698778057"""


class EventsRequestDict(TypedDict):
    entity: dict[str, str]
    start_time: str
    end_time: str
