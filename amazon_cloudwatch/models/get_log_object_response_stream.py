from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fields_data import FieldsData, FieldsDataDict
from .internal_streaming_exception import InternalStreamingException, InternalStreamingExceptionDict


class GetLogObjectResponseStream(SdkBaseModel):
    """Exactly one member is set."""

    fields: Optional[FieldsData] = UNSET
    internal_streaming_exception: Optional[InternalStreamingException] = Field(
        default=UNSET, alias="InternalStreamingException"
    )


class GetLogObjectResponseStreamDict(TypedDict):
    fields: NotRequired[FieldsDataDict]
    internal_streaming_exception: NotRequired[InternalStreamingExceptionDict]
