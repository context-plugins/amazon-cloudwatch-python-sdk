from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldsData(SdkBaseModel):
    data: Optional[str] = UNSET
    """The actual log data content returned in the streaming response. This contains the fields and values of the log
    event in a structured format that can be parsed and processed by the client."""


class FieldsDataDict(TypedDict):
    data: NotRequired[str]
