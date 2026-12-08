from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy import Policy, PolicyDict


class GetDeliveryDestinationPolicyResponse(SdkBaseModel):
    policy: Optional[Policy] = UNSET


class GetDeliveryDestinationPolicyResponseDict(TypedDict):
    policy: NotRequired[PolicyDict]
