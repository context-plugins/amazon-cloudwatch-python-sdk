from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.cloud_watch_event_source import CloudWatchEventSourceOrStr
from .enums.log_filter import LogFilterOrStr


class Observation(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the observation type."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time when the observation was first detected, in epoch seconds."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The time when the observation ended, in epoch seconds."""

    source_type: Optional[str] = Field(default=UNSET, alias="SourceType")
    """The source type of the observation."""

    source_arn: Optional[str] = Field(default=UNSET, alias="SourceARN")
    """The source resource ARN of the observation."""

    log_group: Optional[str] = Field(default=UNSET, alias="LogGroup")
    """The log group name."""

    line_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LineTime")
    """The timestamp in the CloudWatch Logs that specifies when the matched line occurred."""

    log_text: Optional[str] = Field(default=UNSET, alias="LogText")
    """The log text of the observation."""

    log_filter: Optional[LogFilterOrStr] = Field(default=UNSET, alias="LogFilter")
    """The log filter of the observation."""

    metric_namespace: Optional[str] = Field(default=UNSET, alias="MetricNamespace")
    """The namespace of the observation metric."""

    metric_name: Optional[str] = Field(default=UNSET, alias="MetricName")
    """The name of the observation metric."""

    unit: Optional[str] = Field(default=UNSET, alias="Unit")
    """The unit of the source observation metric."""

    value: Optional[float] = Field(default=UNSET, alias="Value")
    """The value of the source observation metric."""

    cloud_watch_event_id: Optional[str] = Field(default=UNSET, alias="CloudWatchEventId")
    """The ID of the CloudWatch Event-based observation related to the detected problem."""

    cloud_watch_event_source: Optional[CloudWatchEventSourceOrStr] = Field(default=UNSET, alias="CloudWatchEventSource")
    """The source of the CloudWatch Event."""

    cloud_watch_event_detail_type: Optional[str] = Field(default=UNSET, alias="CloudWatchEventDetailType")
    """The detail type of the CloudWatch Event-based observation, for example, EC2 Instance State-change
    Notification."""

    health_event_arn: Optional[str] = Field(default=UNSET, alias="HealthEventArn")
    """The Amazon Resource Name (ARN) of the Health Event-based observation."""

    health_service: Optional[str] = Field(default=UNSET, alias="HealthService")
    """The service to which the Health Event belongs, such as EC2."""

    health_event_type_code: Optional[str] = Field(default=UNSET, alias="HealthEventTypeCode")
    """The type of the Health event, for example, AWS_EC2_POWER_CONNECTIVITY_ISSUE."""

    health_event_type_category: Optional[str] = Field(default=UNSET, alias="HealthEventTypeCategory")
    """The category of the Health event, such as issue."""

    health_event_description: Optional[str] = Field(default=UNSET, alias="HealthEventDescription")
    """The description of the Health event provided by the service, such as Amazon EC2."""

    code_deploy_deployment_id: Optional[str] = Field(default=UNSET, alias="CodeDeployDeploymentId")
    """The deployment ID of the CodeDeploy-based observation related to the detected problem."""

    code_deploy_deployment_group: Optional[str] = Field(default=UNSET, alias="CodeDeployDeploymentGroup")
    """The deployment group to which the CodeDeploy deployment belongs."""

    code_deploy_state: Optional[str] = Field(default=UNSET, alias="CodeDeployState")
    """The status of the CodeDeploy deployment, for example SUCCESS or FAILURE."""

    code_deploy_application: Optional[str] = Field(default=UNSET, alias="CodeDeployApplication")
    """The CodeDeploy application to which the deployment belongs."""

    code_deploy_instance_group_id: Optional[str] = Field(default=UNSET, alias="CodeDeployInstanceGroupId")
    """The instance group to which the CodeDeploy instance belongs."""

    ec2_state: Optional[str] = Field(default=UNSET, alias="Ec2State")
    """The state of the instance, such as STOPPING or TERMINATING."""

    rds_event_categories: Optional[str] = Field(default=UNSET, alias="RdsEventCategories")
    """The category of an RDS event."""

    rds_event_message: Optional[str] = Field(default=UNSET, alias="RdsEventMessage")
    """The message of an RDS event."""

    s3_event_name: Optional[str] = Field(default=UNSET, alias="S3EventName")
    """The name of the S3 CloudWatch Event-based observation."""

    states_execution_arn: Optional[str] = Field(default=UNSET, alias="StatesExecutionArn")
    """The Amazon Resource Name (ARN) of the step function execution-based observation."""

    states_arn: Optional[str] = Field(default=UNSET, alias="StatesArn")
    """The Amazon Resource Name (ARN) of the step function-based observation."""

    states_status: Optional[str] = Field(default=UNSET, alias="StatesStatus")
    """The status of the step function-related observation."""

    states_input: Optional[str] = Field(default=UNSET, alias="StatesInput")
    """The input to the step function-based observation."""

    ebs_event: Optional[str] = Field(default=UNSET, alias="EbsEvent")
    """The type of EBS CloudWatch event, such as createVolume, deleteVolume or attachVolume."""

    ebs_result: Optional[str] = Field(default=UNSET, alias="EbsResult")
    """The result of an EBS CloudWatch event, such as failed or succeeded."""

    ebs_cause: Optional[str] = Field(default=UNSET, alias="EbsCause")
    """The cause of an EBS CloudWatch event."""

    ebs_request_id: Optional[str] = Field(default=UNSET, alias="EbsRequestId")
    """The request ID of an EBS CloudWatch event."""

    x_ray_fault_percent: Optional[int] = Field(default=UNSET, alias="XRayFaultPercent")
    """The X-Ray request fault percentage for this node."""

    x_ray_throttle_percent: Optional[int] = Field(default=UNSET, alias="XRayThrottlePercent")
    """The X-Ray request throttle percentage for this node."""

    x_ray_error_percent: Optional[int] = Field(default=UNSET, alias="XRayErrorPercent")
    """The X-Ray request error percentage for this node."""

    x_ray_request_count: Optional[int] = Field(default=UNSET, alias="XRayRequestCount")
    """The X-Ray request count for this node."""

    x_ray_request_average_latency: Optional[int] = Field(default=UNSET, alias="XRayRequestAverageLatency")
    """The X-Ray node request average latency for this node."""

    x_ray_node_name: Optional[str] = Field(default=UNSET, alias="XRayNodeName")
    """The name of the X-Ray node."""

    x_ray_node_type: Optional[str] = Field(default=UNSET, alias="XRayNodeType")
    """The type of the X-Ray node."""


class ObservationDict(TypedDict):
    id: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    source_type: NotRequired[str]
    source_arn: NotRequired[str]
    log_group: NotRequired[str]
    line_time: NotRequired[RFC3339DateTime]
    log_text: NotRequired[str]
    log_filter: NotRequired[LogFilterOrStr]
    metric_namespace: NotRequired[str]
    metric_name: NotRequired[str]
    unit: NotRequired[str]
    value: NotRequired[float]
    cloud_watch_event_id: NotRequired[str]
    cloud_watch_event_source: NotRequired[CloudWatchEventSourceOrStr]
    cloud_watch_event_detail_type: NotRequired[str]
    health_event_arn: NotRequired[str]
    health_service: NotRequired[str]
    health_event_type_code: NotRequired[str]
    health_event_type_category: NotRequired[str]
    health_event_description: NotRequired[str]
    code_deploy_deployment_id: NotRequired[str]
    code_deploy_deployment_group: NotRequired[str]
    code_deploy_state: NotRequired[str]
    code_deploy_application: NotRequired[str]
    code_deploy_instance_group_id: NotRequired[str]
    ec2_state: NotRequired[str]
    rds_event_categories: NotRequired[str]
    rds_event_message: NotRequired[str]
    s3_event_name: NotRequired[str]
    states_execution_arn: NotRequired[str]
    states_arn: NotRequired[str]
    states_status: NotRequired[str]
    states_input: NotRequired[str]
    ebs_event: NotRequired[str]
    ebs_result: NotRequired[str]
    ebs_cause: NotRequired[str]
    ebs_request_id: NotRequired[str]
    x_ray_fault_percent: NotRequired[int]
    x_ray_throttle_percent: NotRequired[int]
    x_ray_error_percent: NotRequired[int]
    x_ray_request_count: NotRequired[int]
    x_ray_request_average_latency: NotRequired[int]
    x_ray_node_name: NotRequired[str]
    x_ray_node_type: NotRequired[str]
