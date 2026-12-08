from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CaptureLimitsConfig(SdkBaseModel):
    max_hits: Optional[int] = Field(default=UNSET, alias="MaxHits")
    """The maximum number of times the instrumentation point can be hit before it is automatically disabled. Defaults to
    100."""

    max_string_length: Optional[int] = Field(default=UNSET, alias="MaxStringLength")
    """The maximum length of captured string values in characters. Strings longer than this are truncated. Defaults to
    128."""

    max_collection_width: Optional[int] = Field(default=UNSET, alias="MaxCollectionWidth")
    """The maximum number of items to capture from any collection to prevent large payloads. Defaults to 10."""

    max_collection_depth: Optional[int] = Field(default=UNSET, alias="MaxCollectionDepth")
    """The maximum nesting depth to traverse inside collections. Defaults to 3."""

    max_stack_frames: Optional[int] = Field(default=UNSET, alias="MaxStackFrames")
    """The maximum number of stack frames to capture in stack traces. Defaults to 2."""

    max_stack_trace_size: Optional[int] = Field(default=UNSET, alias="MaxStackTraceSize")
    """The maximum total size, in bytes, of a captured stack trace. Defaults to 1000."""

    max_object_depth: Optional[int] = Field(default=UNSET, alias="MaxObjectDepth")
    """The maximum depth for nested object traversal when capturing structured data. Defaults to 3."""

    max_fields_per_object: Optional[int] = Field(default=UNSET, alias="MaxFieldsPerObject")
    """The maximum number of fields to capture for any object. Defaults to 10."""


class CaptureLimitsConfigDict(TypedDict):
    max_hits: NotRequired[int]
    max_string_length: NotRequired[int]
    max_collection_width: NotRequired[int]
    max_collection_depth: NotRequired[int]
    max_stack_frames: NotRequired[int]
    max_stack_trace_size: NotRequired[int]
    max_object_depth: NotRequired[int]
    max_fields_per_object: NotRequired[int]
