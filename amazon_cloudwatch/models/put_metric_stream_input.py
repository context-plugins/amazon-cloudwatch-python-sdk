from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.output_format_amazon_cloud_watch_metric_stream_api import OutputFormatAmazonCloudWatchMetricStreamApiOrStr
from .metric_stream_filter import MetricStreamFilter, MetricStreamFilterDict
from .metric_stream_statistics_configuration import (
    MetricStreamStatisticsConfiguration,
    MetricStreamStatisticsConfigurationDict,
)
from .tag_model import TagModel, TagModelDict


class PutMetricStreamInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """If you are creating a new metric stream, this is the name for the new stream. The name must be different than the
    names of other metric streams in this account and Region. If you are updating a metric stream, specify the name of
    that stream here. Valid characters are A-Z, a-z, 0-9, "-" and "_"."""

    include_filters: Optional[list[MetricStreamFilter]] = Field(default=UNSET, alias="IncludeFilters")
    """If you specify this parameter, the stream sends only the metrics from the metric namespaces that you specify
    here. You cannot include IncludeFilters and ExcludeFilters in the same operation."""

    exclude_filters: Optional[list[MetricStreamFilter]] = Field(default=UNSET, alias="ExcludeFilters")
    """If you specify this parameter, the stream sends metrics from all metric namespaces except for the namespaces that
    you specify here. You cannot include ExcludeFilters and IncludeFilters in the same operation."""

    firehose_arn: str = Field(alias="FirehoseArn")
    """The ARN of the Amazon Kinesis Data Firehose delivery stream to use for this metric stream. This Amazon Kinesis
    Data Firehose delivery stream must already exist and must be in the same account as the metric stream."""

    role_arn: str = Field(alias="RoleArn")
    """The ARN of an IAM role that this metric stream will use to access Amazon Kinesis Data Firehose resources. This
    IAM role must already exist and must be in the same account as the metric stream. This IAM role must include the
    following permissions: firehose:PutRecord firehose:PutRecordBatch"""

    output_format: OutputFormatAmazonCloudWatchMetricStreamApiOrStr = Field(alias="OutputFormat")
    """The output format for the stream. Valid values are json, opentelemetry1.0, and opentelemetry0.7. For more
    information about metric stream output formats, see Metric streams output formats."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of key-value pairs to associate with the metric stream. You can associate as many as 50 tags with a metric
    stream. Tags can help you organize and categorize your resources. You can also use them to scope user permissions by
    granting a user permission to access or change only resources with certain tag values. You can use this parameter
    only when you are creating a new metric stream. If you are using this operation to update an existing metric stream,
    any tags you specify in this parameter are ignored. To change the tags of an existing metric stream, use TagResource
    or UntagResource."""

    statistics_configurations: Optional[list[MetricStreamStatisticsConfiguration]] = Field(
        default=UNSET, alias="StatisticsConfigurations"
    )
    """By default, a metric stream always sends the MAX, MIN, SUM, and SAMPLECOUNT statistics for each metric that is
    streamed. You can use this parameter to have the metric stream also send additional statistics in the stream. This
    array can have up to 100 members. For each entry in this array, you specify one or more metrics and the list of
    additional statistics to stream for those metrics. The additional statistics that you can stream depend on the
    stream's OutputFormat. If the OutputFormat is json, you can stream any additional statistic that is supported by
    CloudWatch, listed in CloudWatch stati"""

    include_linked_accounts_metrics: Optional[bool] = Field(default=UNSET, alias="IncludeLinkedAccountsMetrics")
    """If you are creating a metric stream in a monitoring account, specify true to include metrics from source accounts
    in the metric stream."""


class PutMetricStreamInputDict(TypedDict):
    name: str
    include_filters: NotRequired[list[MetricStreamFilterDict]]
    exclude_filters: NotRequired[list[MetricStreamFilterDict]]
    firehose_arn: str
    role_arn: str
    output_format: OutputFormatAmazonCloudWatchMetricStreamApiOrStr
    tags: NotRequired[list[TagModelDict]]
    statistics_configurations: NotRequired[list[MetricStreamStatisticsConfigurationDict]]
    include_linked_accounts_metrics: NotRequired[bool]
