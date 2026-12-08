from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .java_script_source_maps import JavaScriptSourceMaps, JavaScriptSourceMapsDict


class DeobfuscationConfiguration(SdkBaseModel):
    java_script_source_maps: Optional[JavaScriptSourceMaps] = Field(default=UNSET, alias="JavaScriptSourceMaps")


class DeobfuscationConfigurationDict(TypedDict):
    java_script_source_maps: NotRequired[JavaScriptSourceMapsDict]
