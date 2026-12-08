from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RetryConfigInput(SdkBaseModel):
    max_retries: int = Field(alias="MaxRetries")
    """The maximum number of retries. The value must be less than or equal to 2."""


class RetryConfigInputDict(TypedDict):
    max_retries: int
