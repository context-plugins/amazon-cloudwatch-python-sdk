from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DateTimeConverterModel(SdkBaseModel):
    source: str
    """The key to apply the date conversion to."""

    target: str
    """The JSON field to store the result in."""

    target_format: Optional[str] = Field(default=UNSET, alias="targetFormat")
    """The datetime format to use for the converted data in the target field. If you omit this, the default of
    yyyy-MM-dd'T'HH:mm:ss.SSS'Z is used."""

    match_patterns: list[str] = Field(alias="matchPatterns")
    """A list of patterns to match against the source field."""

    source_timezone: Optional[str] = Field(default=UNSET, alias="sourceTimezone")
    """The time zone of the source field. If you omit this, the default used is the UTC zone."""

    target_timezone: Optional[str] = Field(default=UNSET, alias="targetTimezone")
    """The time zone of the target field. If you omit this, the default used is the UTC zone."""

    locale: Optional[str] = UNSET
    """The locale of the source field. If you omit this, the default of locale.ROOT is used."""


class DateTimeConverterModelDict(TypedDict):
    source: str
    target: str
    target_format: NotRequired[str]
    match_patterns: list[str]
    source_timezone: NotRequired[str]
    target_timezone: NotRequired[str]
    locale: NotRequired[str]
