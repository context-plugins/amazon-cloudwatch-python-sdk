from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.flattened_element import FlattenedElementOrStr


class ListToMap(SdkBaseModel):
    source: str
    """The key in the log event that has a list of objects that will be converted to a map."""

    key: str
    """The key of the field to be extracted as keys in the generated map"""

    value_key: Optional[str] = Field(default=UNSET, alias="valueKey")
    """If this is specified, the values that you specify in this parameter will be extracted from the source objects and
    put into the values of the generated map. Otherwise, original objects in the source list will be put into the values
    of the generated map."""

    target: Optional[str] = UNSET
    """The key of the field that will hold the generated map"""

    flatten: Optional[bool] = UNSET
    """A Boolean value to indicate whether the list will be flattened into single items. Specify true to flatten the
    list. The default is false"""

    flattened_element: Optional[FlattenedElementOrStr] = Field(default=UNSET, alias="flattenedElement")
    """If you set flatten to true, use flattenedElement to specify which element, first or last, to keep. You must
    specify this parameter if flatten is true"""


class ListToMapDict(TypedDict):
    source: str
    key: str
    value_key: NotRequired[str]
    target: NotRequired[str]
    flatten: NotRequired[bool]
    flattened_element: NotRequired[FlattenedElementOrStr]
