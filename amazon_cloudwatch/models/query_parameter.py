from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QueryParameter(SdkBaseModel):
    name: str
    """The name of the query parameter. A query parameter name must start with a letter or underscore, and contain only
    letters, digits, and underscores."""

    default_value: Optional[str] = Field(default=UNSET, alias="defaultValue")
    """The default value to use for this query parameter if no value is supplied at execution time."""

    description: Optional[str] = UNSET
    """A description of the query parameter that explains its purpose or expected values."""


class QueryParameterDict(TypedDict):
    name: str
    default_value: NotRequired[str]
    description: NotRequired[str]
