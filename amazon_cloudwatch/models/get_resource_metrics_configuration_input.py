from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetResourceMetricsConfigurationInput(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services resource to retrieve the resource metrics configuration
    for."""


class GetResourceMetricsConfigurationInputDict(TypedDict):
    resource_arn: str
