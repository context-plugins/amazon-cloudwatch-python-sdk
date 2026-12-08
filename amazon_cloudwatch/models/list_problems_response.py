from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .problem import Problem, ProblemDict


class ListProblemsResponse(SdkBaseModel):
    problem_list: Optional[list[Problem]] = Field(default=UNSET, alias="ProblemList")
    """The list of problems."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token used to retrieve the next page of results. This value is null when there are no more results to
    return."""

    resource_group_name: Optional[str] = Field(default=UNSET, alias="ResourceGroupName")
    """The name of the resource group."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID for the resource group owner."""


class ListProblemsResponseDict(TypedDict):
    problem_list: NotRequired[list[ProblemDict]]
    next_token: NotRequired[str]
    resource_group_name: NotRequired[str]
    account_id: NotRequired[str]
