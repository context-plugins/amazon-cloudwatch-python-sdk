from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dependency import Dependency, DependencyDict


class CanaryCodeInput(SdkBaseModel):
    s3_bucket: Optional[str] = Field(default=UNSET, alias="S3Bucket")
    """If your canary script is located in Amazon S3, specify the bucket name here. Do not include s3:// as the start of
    the bucket name."""

    s3_key: Optional[str] = Field(default=UNSET, alias="S3Key")
    """The Amazon S3 key of your script. For more information, see Working with Amazon S3 Objects."""

    s3_version: Optional[str] = Field(default=UNSET, alias="S3Version")
    """The Amazon S3 version ID of your script."""

    zip_file: Optional[str] = Field(default=UNSET, alias="ZipFile")
    """If you input your canary script directly into the canary instead of referring to an Amazon S3 location, the value
    of this parameter is the base64-encoded contents of the .zip file that contains the script. It must be smaller than
    225 Kb. For large canary scripts, we recommend that you use an Amazon S3 location instead of inputting it directly
    with this parameter."""

    handler: Optional[str] = Field(default=UNSET, alias="Handler")
    """The entry point to use for the source code when running the canary. For canaries that use the
    syn-python-selenium-1.0 runtime or a syn-nodejs.puppeteer runtime earlier than syn-nodejs.puppeteer-3.4, the handler
    must be specified as fileName.handler. For syn-python-selenium-1.1, syn-nodejs.puppeteer-3.4, and later runtimes,
    the handler can be specified as fileName.functionName , or you can specify a folder where canary scripts reside as
    folder/fileName.functionName . This field is required when you don't specify BlueprintTypes and is not allowed when
    you specify BlueprintTypes."""

    blueprint_types: Optional[list[str]] = Field(default=UNSET, alias="BlueprintTypes")
    """BlueprintTypes is a list of templates that enable simplified canary creation. You can create canaries for common
    monitoring scenarios by providing only a JSON configuration file instead of writing custom scripts. The only
    supported value is multi-checks. Multi-checks monitors HTTP/DNS/SSL/TCP endpoints with built-in authentication
    schemes (Basic, API Key, OAuth, SigV4) and assertion capabilities. When you specify BlueprintTypes, the Handler
    field cannot be specified since the blueprint provides a pre-defined entry point. BlueprintTypes is supported only
    on canaries for syn-nodejs-3.0 runtime o"""

    dependencies: Optional[list[Dependency]] = Field(default=UNSET, alias="Dependencies")
    """A list of dependencies that should be used for running this canary. Specify the dependencies as a key-value pair,
    where the key is the type of dependency and the value is the dependency reference."""


class CanaryCodeInputDict(TypedDict):
    s3_bucket: NotRequired[str]
    s3_key: NotRequired[str]
    s3_version: NotRequired[str]
    zip_file: NotRequired[str]
    handler: NotRequired[str]
    blueprint_types: NotRequired[list[str]]
    dependencies: NotRequired[list[DependencyDict]]
