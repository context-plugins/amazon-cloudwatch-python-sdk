from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagFilter(SdkBaseModel):
    key: str
    """The tag key to filter on."""

    values: Optional[list[str]] = UNSET
    """An optional list of tag values to filter on. If you specify a filter that contains more than one value for a key,
    the response returns log groups that match any of the specified values for that key. If you don't specify values,
    the response returns all log groups that are tagged with that key, with any or no value. Use * for wildcard
    matching. For example, prod* matches values that start with prod. Use ! as a prefix for negation. For example, !prod
    matches values that are not prod. Exact matching and negation are case-sensitive. Wildcard matching is
    case-insensitive."""


class TagFilterDict(TypedDict):
    key: str
    values: NotRequired[list[str]]
