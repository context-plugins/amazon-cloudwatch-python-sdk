from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .runtime_version import RuntimeVersion, RuntimeVersionDict


class DescribeRuntimeVersionsResponse(SdkBaseModel):
    runtime_versions: Optional[list[RuntimeVersion]] = Field(default=UNSET, alias="RuntimeVersions")
    """An array of objects that display the details about each Synthetics canary runtime version."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates that there is more data available. You can use this token in a subsequent
    DescribeRuntimeVersions operation to retrieve the next set of results."""


class DescribeRuntimeVersionsResponseDict(TypedDict):
    runtime_versions: NotRequired[list[RuntimeVersionDict]]
    next_token: NotRequired[str]
