from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alarm_prom_ql_criteria import AlarmPromQlCriteria, AlarmPromQlCriteriaDict


class EvaluationCriteria(SdkBaseModel):
    """Exactly one member is set."""

    prom_ql_criteria: Optional[AlarmPromQlCriteria] = Field(default=UNSET, alias="PromQLCriteria")


class EvaluationCriteriaDict(TypedDict):
    prom_ql_criteria: NotRequired[AlarmPromQlCriteriaDict]
