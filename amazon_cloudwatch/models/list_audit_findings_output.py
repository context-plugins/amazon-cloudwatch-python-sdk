from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audit_finding import AuditFinding, AuditFindingDict


class ListAuditFindingsOutput(SdkBaseModel):
    start_time: Optional[str] = Field(default=UNSET, alias="StartTime")
    """The start of the time period that the returned audit findings apply to. When used in a raw HTTP Query API, it is
    formatted as epoch time in seconds. For example, 1698778057"""

    end_time: Optional[str] = Field(default=UNSET, alias="EndTime")
    """The end of the time period that the returned audit findings apply to. When used in a raw HTTP Query API, it is
    formatted as epoch time in seconds. For example, 1698778057"""

    audit_findings: list[AuditFinding] = Field(alias="AuditFindings")
    """An array of structures, where each structure contains information about one audit finding, including the auditor
    results, severity, and associated metric and dependency graphs."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Include this value in your next use of this API to get the next set of audit findings."""


class ListAuditFindingsOutputDict(TypedDict):
    start_time: NotRequired[str]
    end_time: NotRequired[str]
    audit_findings: list[AuditFindingDict]
    next_token: NotRequired[str]
