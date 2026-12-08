from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dependency import Dependency, DependencyDict


class CanaryCodeOutput(SdkBaseModel):
    source_location_arn: Optional[str] = Field(default=UNSET, alias="SourceLocationArn")
    """The ARN of the Lambda layer where Synthetics stores the canary script code."""

    handler: Optional[str] = Field(default=UNSET, alias="Handler")
    """The entry point to use for the source code when running the canary. This field is required when you don't specify
    BlueprintTypes and is not allowed when you specify BlueprintTypes."""

    blueprint_types: Optional[list[str]] = Field(default=UNSET, alias="BlueprintTypes")
    """BlueprintTypes is a list of templates that enable simplified canary creation. You can create canaries for common
    monitoring scenarios by providing only a JSON configuration file instead of writing custom scripts. The only
    supported value is multi-checks. Multi-checks monitors HTTP/DNS/SSL/TCP endpoints with built-in authentication
    schemes (Basic, API Key, OAuth, SigV4) and assertion capabilities. When you specify BlueprintTypes, the Handler
    field cannot be specified since the blueprint provides a pre-defined entry point. BlueprintTypes is supported only
    on canaries for syn-nodejs-3.0 runtime o"""

    dependencies: Optional[list[Dependency]] = Field(default=UNSET, alias="Dependencies")
    """A list of dependencies that are used for running this canary. The dependencies are specified as a key-value pair,
    where the key is the type of dependency and the value is the dependency reference."""


class CanaryCodeOutputDict(TypedDict):
    source_location_arn: NotRequired[str]
    handler: NotRequired[str]
    blueprint_types: NotRequired[list[str]]
    dependencies: NotRequired[list[DependencyDict]]
