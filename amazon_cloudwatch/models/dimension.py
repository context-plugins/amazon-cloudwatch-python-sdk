from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Dimension(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the dimension. Dimension names must contain only ASCII characters, must include at least one
    non-whitespace character, and cannot start with a colon (:). ASCII control characters are not supported as part of
    dimension names."""

    value: str = Field(alias="Value")
    """The value of the dimension. Dimension values must contain only ASCII characters and must include at least one
    non-whitespace character. ASCII control characters are not supported as part of dimension values."""


class DimensionDict(TypedDict):
    name: str
    value: str
