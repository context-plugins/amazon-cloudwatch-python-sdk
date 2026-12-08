from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetryConfigOutput(SdkBaseModel):
    max_retries: Optional[int] = Field(default=UNSET, alias="MaxRetries")
    """The maximum number of retries. The value must be less than or equal to 2."""


class RetryConfigOutputDict(TypedDict):
    max_retries: NotRequired[int]
