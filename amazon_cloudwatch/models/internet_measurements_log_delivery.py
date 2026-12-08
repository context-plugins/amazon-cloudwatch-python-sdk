from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_config import S3Config, S3ConfigDict


class InternetMeasurementsLogDelivery(SdkBaseModel):
    s3_config: Optional[S3Config] = Field(default=UNSET, alias="S3Config")


class InternetMeasurementsLogDeliveryDict(TypedDict):
    s3_config: NotRequired[S3ConfigDict]
