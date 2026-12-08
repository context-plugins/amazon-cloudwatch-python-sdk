from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ParseKeyValue(SdkBaseModel):
    source: Optional[str] = UNSET
    """Path to the field in the log event that will be parsed. Use dot notation to access child fields. For example,
    store.book"""

    destination: Optional[str] = UNSET
    """The destination field to put the extracted key-value pairs into"""

    field_delimiter: Optional[str] = Field(default=UNSET, alias="fieldDelimiter")
    """The field delimiter string that is used between key-value pairs in the original log events. If you omit this, the
    ampersand & character is used."""

    key_value_delimiter: Optional[str] = Field(default=UNSET, alias="keyValueDelimiter")
    """The delimiter string to use between the key and value in each pair in the transformed log event. If you omit
    this, the equal = character is used."""

    key_prefix: Optional[str] = Field(default=UNSET, alias="keyPrefix")
    """If you want to add a prefix to all transformed keys, specify it here."""

    non_match_value: Optional[str] = Field(default=UNSET, alias="nonMatchValue")
    """A value to insert into the value field in the result, when a key-value pair is not successfully split."""

    overwrite_if_exists: Optional[bool] = Field(default=UNSET, alias="overwriteIfExists")
    """Specifies whether to overwrite the value if the destination key already exists. If you omit this, the default is
    false."""


class ParseKeyValueDict(TypedDict):
    source: NotRequired[str]
    destination: NotRequired[str]
    field_delimiter: NotRequired[str]
    key_value_delimiter: NotRequired[str]
    key_prefix: NotRequired[str]
    non_match_value: NotRequired[str]
    overwrite_if_exists: NotRequired[bool]
