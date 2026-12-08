from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .health_events_config import HealthEventsConfig, HealthEventsConfigDict
from .internet_measurements_log_delivery import InternetMeasurementsLogDelivery, InternetMeasurementsLogDeliveryDict


class V20210603MonitorsRequestUpdateMonitor(SdkBaseModel):
    resources_to_add: Optional[list[str]] = Field(default=UNSET, alias="ResourcesToAdd")
    """The resources to include in a monitor, which you provide as a set of Amazon Resource Names (ARNs). Resources can
    be VPCs, NLBs, Amazon CloudFront distributions, or Amazon WorkSpaces directories. You can add a combination of VPCs
    and CloudFront distributions, or you can add WorkSpaces directories, or you can add NLBs. You can't add NLBs or
    WorkSpaces directories together with any other resources. If you add only Amazon Virtual Private Clouds resources,
    at least one VPC must have an Internet Gateway attached to it, to make sure that it has internet connectivity."""

    resources_to_remove: Optional[list[str]] = Field(default=UNSET, alias="ResourcesToRemove")
    """The resources to remove from a monitor, which you provide as a set of Amazon Resource Names (ARNs)."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status for a monitor. The accepted values for Status with the UpdateMonitor API call are the following:
    ACTIVE and INACTIVE. The following values are not accepted: PENDING, and ERROR."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive string of up to 64 ASCII characters that you specify to make an idempotent API request.
    You should not reuse the same client token for other API requests."""

    max_city_networks_to_monitor: Optional[int] = Field(default=UNSET, alias="MaxCityNetworksToMonitor")
    """The maximum number of city-networks to monitor for your application. A city-network is the location (city) where
    clients access your application resources from and the ASN or network provider, such as an internet service provider
    (ISP), that clients access the resources through. Setting this limit can help control billing costs."""

    internet_measurements_log_delivery: Optional[InternetMeasurementsLogDelivery] = Field(
        default=UNSET, alias="InternetMeasurementsLogDelivery"
    )
    traffic_percentage_to_monitor: Optional[int] = Field(default=UNSET, alias="TrafficPercentageToMonitor")
    """The percentage of the internet-facing traffic for your application that you want to monitor with this monitor. If
    you set a city-networks maximum, that limit overrides the traffic percentage that you set. To learn more, see
    Choosing an application traffic percentage to monitor in the Amazon CloudWatch Internet Monitor section of the
    CloudWatch User Guide."""

    health_events_config: Optional[HealthEventsConfig] = Field(default=UNSET, alias="HealthEventsConfig")


class V20210603MonitorsRequestUpdateMonitorDict(TypedDict):
    resources_to_add: NotRequired[list[str]]
    resources_to_remove: NotRequired[list[str]]
    status: NotRequired[str]
    client_token: NotRequired[str]
    max_city_networks_to_monitor: NotRequired[int]
    internet_measurements_log_delivery: NotRequired[InternetMeasurementsLogDeliveryDict]
    traffic_percentage_to_monitor: NotRequired[int]
    health_events_config: NotRequired[HealthEventsConfigDict]
