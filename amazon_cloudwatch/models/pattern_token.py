from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PatternToken(SdkBaseModel):
    dynamic_token_position: Optional[int] = Field(default=UNSET, alias="dynamicTokenPosition")
    """For a dynamic token, this indicates where in the pattern that this token appears, related to other dynamic
    tokens. The dynamic token that appears first has a value of 1, the one that appears second is 2, and so on."""

    is_dynamic: Optional[bool] = Field(default=UNSET, alias="isDynamic")
    """Specifies whether this is a dynamic token."""

    token_string: Optional[str] = Field(default=UNSET, alias="tokenString")
    """The string represented by this token. If this is a dynamic token, the value will be"""

    enumerations: Optional[dict[str, int]] = UNSET
    """Contains the values found for a dynamic token, and the number of times each value was found."""

    inferred_token_name: Optional[str] = Field(default=UNSET, alias="inferredTokenName")
    """A name that CloudWatch Logs assigned to this dynamic token to make the pattern more readable. The string part of
    the inferredTokenName gives you a clearer idea of the content of this token. The number part of the
    inferredTokenName shows where in the pattern this token appears, compared to other dynamic tokens. CloudWatch Logs
    assigns the string part of the name based on analyzing the content of the log events that contain it. For example,
    an inferred token name of IPAddress-3 means that the token represents an IP address, and this token is the third
    dynamic token in the pattern."""


class PatternTokenDict(TypedDict):
    dynamic_token_position: NotRequired[int]
    is_dynamic: NotRequired[bool]
    token_string: NotRequired[str]
    enumerations: NotRequired[dict[str, int]]
    inferred_token_name: NotRequired[str]
