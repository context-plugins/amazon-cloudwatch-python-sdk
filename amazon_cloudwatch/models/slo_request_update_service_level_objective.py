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


class SloRequestUpdateServiceLevelObjective(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """An optional description for the SLO."""

    sli_config: Optional[ServiceLevelIndicatorConfig] = Field(default=UNSET, alias="SliConfig")
    request_based_sli_config: Optional[RequestBasedServiceLevelIndicatorConfig] = Field(
        default=UNSET, alias="RequestBasedSliConfig"
    )
    goal: Optional[Goal] = Field(default=UNSET, alias="Goal")
    burn_rate_configurations: Optional[list[BurnRateConfiguration]] = Field(
        default=UNSET, alias="BurnRateConfigurations"
    )
    """Use this array to create burn rates for this SLO. Each burn rate is a metric that indicates how fast the service
    is consuming the error budget, relative to the attainment goal of the SLO."""

    auto_investigation_enabled: Optional[bool] = Field(default=UNSET, alias="AutoInvestigationEnabled")
    """Indicates whether DevOps Agent will automatically investigate this SLO when it is breached"""


class SloRequestUpdateServiceLevelObjectiveDict(TypedDict):
    description: NotRequired[str]
    sli_config: NotRequired[ServiceLevelIndicatorConfigDict]
    request_based_sli_config: NotRequired[RequestBasedServiceLevelIndicatorConfigDict]
    goal: NotRequired[GoalDict]
    burn_rate_configurations: NotRequired[list[BurnRateConfigurationDict]]
    auto_investigation_enabled: NotRequired[bool]
