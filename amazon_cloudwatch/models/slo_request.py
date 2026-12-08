from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .burn_rate_configuration import BurnRateConfiguration, BurnRateConfigurationDict
from .goal import Goal, GoalDict
from .request_based_service_level_indicator_config import (
    RequestBasedServiceLevelIndicatorConfig,
    RequestBasedServiceLevelIndicatorConfigDict,
)
from .service_level_indicator_config import ServiceLevelIndicatorConfig, ServiceLevelIndicatorConfigDict
from .tag_model import TagModel, TagModelDict


class SloRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """A name for this SLO."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """An optional description for this SLO."""

    sli_config: Optional[ServiceLevelIndicatorConfig] = Field(default=UNSET, alias="SliConfig")
    request_based_sli_config: Optional[RequestBasedServiceLevelIndicatorConfig] = Field(
        default=UNSET, alias="RequestBasedSliConfig"
    )
    goal: Optional[Goal] = Field(default=UNSET, alias="Goal")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of key-value pairs to associate with the SLO. You can associate as many as 50 tags with an SLO. To be able
    to associate tags with the SLO when you create the SLO, you must have the cloudwatch:TagResource permission. Tags
    can help you organize and categorize your resources. You can also use them to scope user permissions by granting a
    user permission to access or change only resources with certain tag values."""

    burn_rate_configurations: Optional[list[BurnRateConfiguration]] = Field(
        default=UNSET, alias="BurnRateConfigurations"
    )
    """Use this array to create burn rates for this SLO. Each burn rate is a metric that indicates how fast the service
    is consuming the error budget, relative to the attainment goal of the SLO."""

    create_recommended_slo: Optional[bool] = Field(default=UNSET, alias="CreateRecommendedSlo")
    """Set this to true to create a recommended SLO out of the box. When set to true, you don't need to specify the
    MetricThreshold or ComparisonOperator in the SliConfig or RequestBasedSliConfig. The default value is false. This is
    supported for SLOs on a service, service operation, or a dependency."""

    auto_investigation_enabled: Optional[bool] = Field(default=UNSET, alias="AutoInvestigationEnabled")
    """Indicates whether DevOps Agent will automatically investigate this SLO when it is breached"""


class SloRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    sli_config: NotRequired[ServiceLevelIndicatorConfigDict]
    request_based_sli_config: NotRequired[RequestBasedServiceLevelIndicatorConfigDict]
    goal: NotRequired[GoalDict]
    tags: NotRequired[list[TagModelDict]]
    burn_rate_configurations: NotRequired[list[BurnRateConfigurationDict]]
    create_recommended_slo: NotRequired[bool]
    auto_investigation_enabled: NotRequired[bool]
