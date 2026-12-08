from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class Dependency(SdkBaseModel):
    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="Type")
    """The type of dependency. Valid value is LambdaLayer."""

    reference: str = Field(alias="Reference")
    """The dependency reference. For Lambda layers, this is the ARN of the Lambda layer. For more information about
    Lambda ARN format, see Lambda."""


class DependencyDict(TypedDict):
    type_: NotRequired[TypeOrStr]
    reference: str
