from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisassociateSourceFromS3TableIntegrationResponse(SdkBaseModel):
    identifier: Optional[str] = UNSET
    """The unique identifier of the association that was removed."""


class DisassociateSourceFromS3TableIntegrationResponseDict(TypedDict):
    identifier: NotRequired[str]
