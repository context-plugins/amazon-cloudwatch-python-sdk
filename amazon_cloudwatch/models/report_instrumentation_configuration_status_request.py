from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .instrumentation_configuration_status_report import (
    InstrumentationConfigurationStatusReport,
    InstrumentationConfigurationStatusReportDict,
)


class ReportInstrumentationConfigurationStatusRequest(SdkBaseModel):
    service: str = Field(alias="Service")
    """The service that the reported configurations belong to."""

    environment: str = Field(alias="Environment")
    """The environment that the service is running in."""

    configurations: list[InstrumentationConfigurationStatusReport] = Field(alias="Configurations")
    """An array of configuration status reports (up to 100) that include the instrumentation type, signal type, location
    hash, status, timestamp, and optional error cause."""


class ReportInstrumentationConfigurationStatusRequestDict(TypedDict):
    service: str
    environment: str
    configurations: list[InstrumentationConfigurationStatusReportDict]
