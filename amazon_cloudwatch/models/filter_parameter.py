from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FilterParameter(SdkBaseModel):
    field: Optional[str] = Field(default=UNSET, alias="Field")
    """A data field that you want to filter, to further scope your application's Internet Monitor data in a repository
    that you created by running a query. A field might be city, for example. The field must be one of the fields that
    was returned by the specific query that you used to create the repository."""

    operator: Optional[str] = Field(default=UNSET, alias="Operator")
    """The operator to use with the filter field and a value, such as not_equals."""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """One or more values to be used, together with the specified operator, to filter data for a query. For example, you
    could specify an array of values such as ["Seattle", "Redmond"]. Values in the array are separated by commas."""


class FilterParameterDict(TypedDict):
    field: NotRequired[str]
    operator: NotRequired[str]
    values: NotRequired[list[str]]
