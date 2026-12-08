from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.output_format_metric_stream_entry import OutputFormatMetricStreamEntryOrStr


class MetricStreamEntry(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the metric stream."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """The date that the metric stream was originally created."""

    last_update_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateDate")
    """The date that the configuration of this metric stream was most recently updated."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the metric stream."""

    firehose_arn: Optional[str] = Field(default=UNSET, alias="FirehoseArn")
    """The ARN of the Kinesis Firehose devlivery stream that is used for this metric stream."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The current state of this stream. Valid values are running and stopped."""

    output_format: Optional[OutputFormatMetricStreamEntryOrStr] = Field(default=UNSET, alias="OutputFormat")
    """The output format of this metric stream. Valid values are json, opentelemetry1.0, and opentelemetry0.7."""


class MetricStreamEntryDict(TypedDict):
    arn: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_update_date: NotRequired[RFC3339DateTime]
    name: NotRequired[str]
    firehose_arn: NotRequired[str]
    state: NotRequired[str]
    output_format: NotRequired[OutputFormatMetricStreamEntryOrStr]
