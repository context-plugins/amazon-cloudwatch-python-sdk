from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AlarmPromQlCriteria(SdkBaseModel):
    query: str = Field(alias="Query")
    """The PromQL query that the alarm evaluates. The query must return a result of vector type. Each entry in the
    vector result represents an alarm contributor."""

    pending_period: Optional[int] = Field(default=UNSET, alias="PendingPeriod")
    """The duration, in seconds, that a contributor must be continuously breaching before it transitions to the ALARM
    state."""

    recovery_period: Optional[int] = Field(default=UNSET, alias="RecoveryPeriod")
    """The duration, in seconds, that a contributor must continuously not be breaching before it transitions back to the
    OK state."""


class AlarmPromQlCriteriaDict(TypedDict):
    query: str
    pending_period: NotRequired[int]
    recovery_period: NotRequired[int]
