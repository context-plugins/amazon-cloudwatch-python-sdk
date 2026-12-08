from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AlarmTagsPropagation(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """Set to true to include the alarm's tags. Set to false to stop including them. When this is true, you must have
    the cloudwatch:ListTagsForResource permission on the alarm to create or update it."""

    included_tag_keys: Optional[list[str]] = Field(default=UNSET, alias="IncludedTagKeys")
    """The tag keys to include. Only the alarm's tags with these keys are included. You can specify 1 to 50 tag keys.
    Each tag key must be 1 to 128 characters long. You can't specify both IncludedTagKeys and ExcludedTagKeys."""

    excluded_tag_keys: Optional[list[str]] = Field(default=UNSET, alias="ExcludedTagKeys")
    """The tag keys to exclude. All of the alarm's tags except those with these keys are included. You can specify 1 to
    50 tag keys. Each tag key must be 1 to 128 characters long. You can't specify both IncludedTagKeys and
    ExcludedTagKeys."""


class AlarmTagsPropagationDict(TypedDict):
    enabled: bool
    included_tag_keys: NotRequired[list[str]]
    excluded_tag_keys: NotRequired[list[str]]
