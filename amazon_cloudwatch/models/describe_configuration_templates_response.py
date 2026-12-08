from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_template import ConfigurationTemplate, ConfigurationTemplateDict


class DescribeConfigurationTemplatesResponse(SdkBaseModel):
    configuration_templates: Optional[list[ConfigurationTemplate]] = Field(
        default=UNSET, alias="configurationTemplates"
    )
    """An array of objects, where each object describes one configuration template that matches the filters that you
    specified in the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class DescribeConfigurationTemplatesResponseDict(TypedDict):
    configuration_templates: NotRequired[list[ConfigurationTemplateDict]]
    next_token: NotRequired[str]
