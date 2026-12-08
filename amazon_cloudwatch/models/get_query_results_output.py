from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query_field import QueryField, QueryFieldDict


class GetQueryResultsOutput(SdkBaseModel):
    fields: list[QueryField] = Field(alias="Fields")
    """The fields that the query returns data for. Fields are name-data type pairs, such as availability_score-float."""

    data: list[list[str]] = Field(alias="Data")
    """The data results that the query returns. Data is returned in arrays, aligned with the Fields for the query, which
    creates a repository of Amazon CloudWatch Internet Monitor information for your application. Then, you can filter
    the information in the repository by using FilterParameters that you define."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. You receive this token from a previous call."""


class GetQueryResultsOutputDict(TypedDict):
    fields: list[QueryFieldDict]
    data: list[list[str]]
    next_token: NotRequired[str]
