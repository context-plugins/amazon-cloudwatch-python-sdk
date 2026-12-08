from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CompositeSliComponent(SdkBaseModel):
    """Exactly one member is set."""

    operation_name: Optional[str] = Field(default=UNSET, alias="OperationName")
    """The name of the operation to include in the composite SLI."""


class CompositeSliComponentDict(TypedDict):
    operation_name: NotRequired[str]
