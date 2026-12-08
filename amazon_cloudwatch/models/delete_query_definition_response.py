from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteQueryDefinitionResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    """A value of TRUE indicates that the operation succeeded. FALSE indicates that the operation failed."""


class DeleteQueryDefinitionResponseDict(TypedDict):
    success: NotRequired[bool]
