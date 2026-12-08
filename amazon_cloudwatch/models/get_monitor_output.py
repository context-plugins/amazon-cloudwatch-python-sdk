from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .health_events_config import HealthEventsConfig, HealthEventsConfigDict
from .internet_measurements_log_delivery import InternetMeasurementsLogDelivery, InternetMeasurementsLogDeliveryDict


class GetMonitorOutput(SdkBaseModel):
    monitor_name: str = Field(alias="MonitorName")
    """The name of the monitor."""

    monitor_arn: str = Field(alias="MonitorArn")
    """The Amazon Resource Name (ARN) of the monitor."""

    resources: list[str] = Field(alias="Resources")
    """The resources monitored by the monitor. Resources are listed by their Amazon Resource Names (ARNs)."""

    status: str = Field(alias="Status")
    """The status of the monitor."""

    created_at: str = Field(alias="CreatedAt")
    """The time when the monitor was created."""

    modified_at: str = Field(alias="ModifiedAt")
    """The last time that the monitor was modified."""

    processing_status: Optional[str] = Field(default=UNSET, alias="ProcessingStatus")
    """The health of the data processing for the monitor."""

    processing_status_info: Optional[str] = Field(default=UNSET, alias="ProcessingStatusInfo")
    """Additional information about the health of the data processing for the monitor."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags that have been added to monitor."""

    max_city_networks_to_monitor: Optional[int] = Field(default=UNSET, alias="MaxCityNetworksToMonitor")
    """The maximum number of city-networks to monitor for your resources. A city-network is the location (city) where
    clients access your application resources from and the ASN or network provider, such as an internet service provider
    (ISP), that clients access the resources through. This limit can help control billing costs. To learn more, see
    Choosing a city-network maximum value in the Amazon CloudWatch Internet Monitor section of the CloudWatch User
    Guide."""

    internet_measurements_log_delivery: Optional[InternetMeasurementsLogDelivery] = Field(
        default=UNSET, alias="InternetMeasurementsLogDelivery"
    )
    traffic_percentage_to_monitor: Optional[int] = Field(default=UNSET, alias="TrafficPercentageToMonitor")
    """The percentage of the internet-facing traffic for your application to monitor with this monitor. If you set a
    city-networks maximum, that limit overrides the traffic percentage that you set. To learn more, see Choosing an
    application traffic percentage to monitor in the Amazon CloudWatch Internet Monitor section of the CloudWatch User
    Guide."""

    health_events_config: Optional[HealthEventsConfig] = Field(default=UNSET, alias="HealthEventsConfig")


class GetMonitorOutputDict(TypedDict):
    monitor_name: str
    monitor_arn: str
    resources: list[str]
    status: str
    created_at: str
    modified_at: str
    processing_status: NotRequired[str]
    processing_status_info: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    max_city_networks_to_monitor: NotRequired[int]
    internet_measurements_log_delivery: NotRequired[InternetMeasurementsLogDeliveryDict]
    traffic_percentage_to_monitor: NotRequired[int]
    health_events_config: NotRequired[HealthEventsConfigDict]
