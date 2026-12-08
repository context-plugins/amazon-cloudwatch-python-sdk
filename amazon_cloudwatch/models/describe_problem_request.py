from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeProblemRequest(SdkBaseModel):
    problem_id: str = Field(alias="ProblemId")
    """The ID of the problem."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID for the owner of the resource group affected by the problem."""


class DescribeProblemRequestDict(TypedDict):
    problem_id: str
    account_id: NotRequired[str]
