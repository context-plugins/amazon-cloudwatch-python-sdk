from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SubstituteStringEntry(SdkBaseModel):
    source: str
    """The key to modify"""

    from_: str = Field(alias="from")
    r"""The regular expression string to be replaced. Special regex characters such as [ and ] must be escaped using \\
    when using double quotes and with \ when using single quotes. For more information, see Class Pattern on the Oracle
    web site."""

    to: str
    """The string to be substituted for each match of from"""


class SubstituteStringEntryDict(TypedDict):
    source: str
    from_: str
    to: str
