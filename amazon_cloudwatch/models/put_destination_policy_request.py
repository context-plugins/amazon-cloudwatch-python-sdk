from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutDestinationPolicyRequest(SdkBaseModel):
    destination_name: str = Field(alias="destinationName")
    """A name for an existing destination."""

    access_policy: str = Field(alias="accessPolicy")
    """An IAM policy document that authorizes cross-account users to deliver their log events to the associated
    destination. This can be up to 5120 bytes."""

    force_update: Optional[bool] = Field(default=UNSET, alias="forceUpdate")
    """Specify true if you are updating an existing destination policy to grant permission to an organization ID instead
    of granting permission to individual Amazon Web Services accounts. Before you update a destination policy this way,
    you must first update the subscription filters in the accounts that send logs to this destination. If you do not,
    the subscription filters might stop working. By specifying true for forceUpdate, you are affirming that you have
    already updated the subscription filters. For more information, see Updating an existing cross-account subscription
    If you omit this parameter,"""


class PutDestinationPolicyRequestDict(TypedDict):
    destination_name: str
    access_policy: str
    force_update: NotRequired[bool]
