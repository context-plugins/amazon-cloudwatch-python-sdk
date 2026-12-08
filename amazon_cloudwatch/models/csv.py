from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Csv(SdkBaseModel):
    quote_character: Optional[str] = Field(default=UNSET, alias="quoteCharacter")
    """The character used used as a text qualifier for a single column of data. If you omit this, the double quotation
    mark " character is used."""

    delimiter: Optional[str] = UNSET
    """The character used to separate each column in the original comma-separated value log event. If you omit this, the
    processor looks for the comma , character as the delimiter."""

    columns: Optional[list[str]] = UNSET
    """An array of names to use for the columns in the transformed log event. If you omit this, default column names
    ([column_1, column_2 ...]) are used."""

    source: Optional[str] = UNSET
    """The path to the field in the log event that has the comma separated values to be parsed. If you omit this value,
    the whole log message is processed."""

    destination: Optional[str] = UNSET
    """The path to the parent field to put transformed key value pairs under. If you omit this value, the key value
    pairs will be placed under the root node."""


class CsvDict(TypedDict):
    quote_character: NotRequired[str]
    delimiter: NotRequired[str]
    columns: NotRequired[list[str]]
    source: NotRequired[str]
    destination: NotRequired[str]
