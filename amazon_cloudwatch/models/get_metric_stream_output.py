from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.output_format_amazon_cloud_watch_metric_stream_api import OutputFormatAmazonCloudWatchMetricStreamApiOrStr
from .metric_stream_filter import MetricStreamFilter, MetricStreamFilterDict
from .metric_stream_statistics_configuration import (
    MetricStreamStatisticsConfiguration,
    MetricStreamStatisticsConfigurationDict,
)


class GetMetricStreamOutput(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the metric stream."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the metric stream."""

    include_filters: Optional[list[MetricStreamFilter]] = Field(default=UNSET, alias="IncludeFilters")
    """If this array of metric namespaces is present, then these namespaces are the only metric namespaces that are
    streamed by this metric stream."""

    exclude_filters: Optional[list[MetricStreamFilter]] = Field(default=UNSET, alias="ExcludeFilters")
    """If this array of metric namespaces is present, then these namespaces are the only metric namespaces that are not
    streamed by this metric stream. In this case, all other metric namespaces in the account are streamed by this metric
    stream."""

    firehose_arn: Optional[str] = Field(default=UNSET, alias="FirehoseArn")
    """The ARN of the Amazon Kinesis Data Firehose delivery stream that is used by this metric stream."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The ARN of the IAM role that is used by this metric stream."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The state of the metric stream. The possible values are running and stopped."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """The date that the metric stream was created."""

    last_update_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateDate")
    """The date of the most recent update to the metric stream's configuration."""

    output_format: Optional[OutputFormatAmazonCloudWatchMetricStreamApiOrStr] = Field(
        default=UNSET, alias="OutputFormat"
    )
    """The output format for the stream. Valid values are json, opentelemetry1.0, and opentelemetry0.7. For more
    information about metric stream output formats, see Metric streams output formats."""

    statistics_configurations: Optional[list[MetricStreamStatisticsConfiguration]] = Field(
        default=UNSET, alias="StatisticsConfigurations"
    )
    """Each entry in this array displays information about one or more metrics that include additional statistics in the
    metric stream. For more information about the additional statistics, see CloudWatch statistics definitions."""

    include_linked_accounts_metrics: Optional[bool] = Field(default=UNSET, alias="IncludeLinkedAccountsMetrics")
    """If this is true and this metric stream is in a monitoring account, then the stream includes metrics from source
    accounts that the monitoring account is linked to."""


class GetMetricStreamOutputDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    include_filters: NotRequired[list[MetricStreamFilterDict]]
    exclude_filters: NotRequired[list[MetricStreamFilterDict]]
    firehose_arn: NotRequired[str]
    role_arn: NotRequired[str]
    state: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_update_date: NotRequired[RFC3339DateTime]
    output_format: NotRequired[OutputFormatAmazonCloudWatchMetricStreamApiOrStr]
    statistics_configurations: NotRequired[list[MetricStreamStatisticsConfigurationDict]]
    include_linked_accounts_metrics: NotRequired[bool]
