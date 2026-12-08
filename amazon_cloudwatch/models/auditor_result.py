from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.severity import SeverityOrStr


class AuditorResult(SdkBaseModel):
    auditor: Optional[str] = Field(default=UNSET, alias="Auditor")
    """The name of the auditor algorithm that generated this result."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A detailed description of the audit finding, explaining what was observed and potential implications."""

    data: Optional[dict[str, str]] = Field(default=UNSET, alias="Data")
    """This is a string-to-string map. It contains additional data about the result of an automated audit analysis."""

    severity: Optional[SeverityOrStr] = Field(default=UNSET, alias="Severity")
    """The severity level of this audit finding, indicating the importance and potential impact of the issue."""


class AuditorResultDict(TypedDict):
    auditor: NotRequired[str]
    description: NotRequired[str]
    data: NotRequired[dict[str, str]]
    severity: NotRequired[SeverityOrStr]
