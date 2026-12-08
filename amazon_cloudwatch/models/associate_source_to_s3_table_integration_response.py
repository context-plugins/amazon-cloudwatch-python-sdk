from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssociateSourceToS3TableIntegrationResponse(SdkBaseModel):
    identifier: Optional[str] = UNSET
    """The unique identifier for the association between the data source and S3 Table Integration."""


class AssociateSourceToS3TableIntegrationResponseDict(TypedDict):
    identifier: NotRequired[str]
