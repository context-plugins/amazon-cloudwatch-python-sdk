from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class RuntimeVersion(SdkBaseModel):
    version_name: Optional[str] = Field(default=UNSET, alias="VersionName")
    """The name of the runtime version. For a list of valid runtime versions, see Canary Runtime Versions."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the runtime version, created by Amazon."""

    release_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReleaseDate")
    """The date that the runtime version was released."""

    deprecation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeprecationDate")
    """If this runtime version is deprecated, this value is the date of deprecation."""


class RuntimeVersionDict(TypedDict):
    version_name: NotRequired[str]
    description: NotRequired[str]
    release_date: NotRequired[RFC3339DateTime]
    deprecation_date: NotRequired[RFC3339DateTime]
