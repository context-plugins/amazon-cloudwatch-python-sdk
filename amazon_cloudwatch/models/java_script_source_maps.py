from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JavaScriptSourceMaps(SdkBaseModel):
    status: str = Field(alias="Status")
    """Specifies whether JavaScript error stack traces should be unminified for this app monitor. The default is for
    JavaScript error stack trace unminification to be DISABLED."""

    s3_uri: Optional[str] = Field(default=UNSET, alias="S3Uri")
    """The S3Uri of the bucket or folder that stores the source map files. It is required if status is ENABLED."""


class JavaScriptSourceMapsDict(TypedDict):
    status: str
    s3_uri: NotRequired[str]
