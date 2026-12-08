from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_state import ServiceState, ServiceStateDict


class ListServiceStatesOutput(SdkBaseModel):
    start_time: str = Field(alias="StartTime")
    """The start of the time period that the returned information applies to. When used in a raw HTTP Query API, it is
    formatted as epoch time in seconds. For example, 1698778057."""

    end_time: str = Field(alias="EndTime")
    """The end of the time period that the returned information applies to. When used in a raw HTTP Query API, it is
    formatted as epoch time in seconds. For example, 1698778057."""

    service_states: list[ServiceState] = Field(alias="ServiceStates")
    """An array of structures, where each structure contains information about the state of one service, including its
    latest change events such as deployments."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Include this value in your next use of this API to get the next set of service states."""


class ListServiceStatesOutputDict(TypedDict):
    start_time: str
    end_time: str
    service_states: list[ServiceStateDict]
    next_token: NotRequired[str]
