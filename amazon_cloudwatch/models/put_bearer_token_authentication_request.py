from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutBearerTokenAuthenticationRequest(SdkBaseModel):
    log_group_identifier: str = Field(alias="logGroupIdentifier")
    r"""The name or ARN of the log group. Type: String Length Constraints: Minimum length of 1. Maximum length of 512.
    Pattern: [\.\-_/#A-Za-z0-9]+ Required: Yes"""

    bearer_token_authentication_enabled: bool = Field(alias="bearerTokenAuthenticationEnabled")
    """Whether to enable bearer token authentication. Type: Boolean Required: Yes"""


class PutBearerTokenAuthenticationRequestDict(TypedDict):
    log_group_identifier: str
    bearer_token_authentication_enabled: bool
