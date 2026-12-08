from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .instrumentation_configuration import InstrumentationConfiguration, InstrumentationConfigurationDict


class GetInstrumentationConfigurationResponse(SdkBaseModel):
    configuration: InstrumentationConfiguration = Field(alias="Configuration")


class GetInstrumentationConfigurationResponseDict(TypedDict):
    configuration: InstrumentationConfigurationDict
