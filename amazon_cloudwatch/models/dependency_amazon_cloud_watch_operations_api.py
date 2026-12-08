from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_dependency import TypeDependencyOrStr


class DependencyAmazonCloudWatchOperationsApi(SdkBaseModel):
    type_: Optional[TypeDependencyOrStr] = Field(default=UNSET, alias="Type")
    """The type of dependency. Valid value is LambdaLayer."""

    reference: str = Field(alias="Reference")
    """The dependency reference. For Lambda layers, this is the ARN of the Lambda layer. For more information about
    Lambda ARN format, see Lambda."""


class DependencyAmazonCloudWatchOperationsApiDict(TypedDict):
    type_: NotRequired[TypeDependencyOrStr]
    reference: str
