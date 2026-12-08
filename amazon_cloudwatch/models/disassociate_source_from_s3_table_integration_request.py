from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisassociateSourceFromS3TableIntegrationRequest(SdkBaseModel):
    identifier: str
    """The unique identifier of the association to remove between the data source and S3 Table Integration."""


class DisassociateSourceFromS3TableIntegrationRequestDict(TypedDict):
    identifier: str
