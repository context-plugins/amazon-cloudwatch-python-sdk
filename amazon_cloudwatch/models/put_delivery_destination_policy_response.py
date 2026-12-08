from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy import Policy, PolicyDict


class PutDeliveryDestinationPolicyResponse(SdkBaseModel):
    policy: Optional[Policy] = UNSET


class PutDeliveryDestinationPolicyResponseDict(TypedDict):
    policy: NotRequired[PolicyDict]
