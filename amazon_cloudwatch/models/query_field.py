from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QueryField(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of a field to query your application's Amazon CloudWatch Internet Monitor data for, such as
    availability_score."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The data type for a query field, which must correspond to the field you're defining for QueryField. For example,
    if the query field name is availability_score, the data type is float."""


class QueryFieldDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[str]
