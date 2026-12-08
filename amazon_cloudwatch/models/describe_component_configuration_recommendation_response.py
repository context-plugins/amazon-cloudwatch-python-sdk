from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeComponentConfigurationRecommendationResponse(SdkBaseModel):
    component_configuration: Optional[str] = Field(default=UNSET, alias="ComponentConfiguration")
    """The recommended configuration settings of the component. The value is the escaped JSON of the configuration."""


class DescribeComponentConfigurationRecommendationResponseDict(TypedDict):
    component_configuration: NotRequired[str]
