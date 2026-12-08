from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .health_events_config import HealthEventsConfig, HealthEventsConfigDict
from .internet_measurements_log_delivery import InternetMeasurementsLogDelivery, InternetMeasurementsLogDeliveryDict


class V20210603MonitorsRequest(SdkBaseModel):
    monitor_name: str = Field(alias="MonitorName")
    """The name of the monitor."""

    resources: Optional[list[str]] = Field(default=UNSET, alias="Resources")
    """The resources to include in a monitor, which you provide as a set of Amazon Resource Names (ARNs). Resources can
    be VPCs, NLBs, Amazon CloudFront distributions, or Amazon WorkSpaces directories. You can add a combination of VPCs
    and CloudFront distributions, or you can add WorkSpaces directories, or you can add NLBs. You can't add NLBs or
    WorkSpaces directories together with any other resources. If you add only Amazon VPC resources, at least one VPC
    must have an Internet Gateway attached to it, to make sure that it has internet connectivity."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive string of up to 64 ASCII characters that you specify to make an idempotent API request.
    Don't reuse the same client token for other API requests."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags for a monitor. You can add a maximum of 50 tags in Internet Monitor."""

    max_city_networks_to_monitor: Optional[int] = Field(default=UNSET, alias="MaxCityNetworksToMonitor")
    """The maximum number of city-networks to monitor for your resources. A city-network is the location (city) where
    clients access your application resources from and the ASN or network provider, such as an internet service provider
    (ISP), that clients access the resources through. Setting this limit can help control billing costs. To learn more,
    see Choosing a city-network maximum value in the Amazon CloudWatch Internet Monitor section of the CloudWatch User
    Guide."""

    internet_measurements_log_delivery: Optional[InternetMeasurementsLogDelivery] = Field(
        default=UNSET, alias="InternetMeasurementsLogDelivery"
    )
    traffic_percentage_to_monitor: Optional[int] = Field(default=UNSET, alias="TrafficPercentageToMonitor")
    """The percentage of the internet-facing traffic for your application that you want to monitor with this monitor. If
    you set a city-networks maximum, that limit overrides the traffic percentage that you set. To learn more, see
    Choosing an application traffic percentage to monitor in the Amazon CloudWatch Internet Monitor section of the
    CloudWatch User Guide."""

    health_events_config: Optional[HealthEventsConfig] = Field(default=UNSET, alias="HealthEventsConfig")


class V20210603MonitorsRequestDict(TypedDict):
    monitor_name: str
    resources: NotRequired[list[str]]
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    max_city_networks_to_monitor: NotRequired[int]
    internet_measurements_log_delivery: NotRequired[InternetMeasurementsLogDeliveryDict]
    traffic_percentage_to_monitor: NotRequired[int]
    health_events_config: NotRequired[HealthEventsConfigDict]
