from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workload import Workload, WorkloadDict


class ListWorkloadsResponse(SdkBaseModel):
    workload_list: Optional[list[Workload]] = Field(default=UNSET, alias="WorkloadList")
    """The list of workloads."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to request the next page of results."""


class ListWorkloadsResponseDict(TypedDict):
    workload_list: NotRequired[list[WorkloadDict]]
    next_token: NotRequired[str]
