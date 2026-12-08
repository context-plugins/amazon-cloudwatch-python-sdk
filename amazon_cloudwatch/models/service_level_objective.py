from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .burn_rate_configuration import BurnRateConfiguration, BurnRateConfigurationDict
from .enums.evaluation_type_service_level_objective_summary import EvaluationTypeServiceLevelObjectiveSummaryOrStr
from .enums.metric_source_type import MetricSourceTypeOrStr
from .goal import Goal, GoalDict
from .request_based_service_level_indicator import (
    RequestBasedServiceLevelIndicator,
    RequestBasedServiceLevelIndicatorDict,
)
from .service_level_indicator import ServiceLevelIndicator, ServiceLevelIndicatorDict


class ServiceLevelObjective(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The ARN of this SLO."""

    name: str = Field(alias="Name")
    """The name of this SLO."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description that you created for this SLO."""

    created_time: str = Field(alias="CreatedTime")
    """The date and time that this SLO was created. When used in a raw HTTP Query API, it is formatted as
    yyyy-MM-dd'T'HH:mm:ss. For example, 2019-07-01T23:59:59."""

    last_updated_time: str = Field(alias="LastUpdatedTime")
    """The time that this SLO was most recently updated. When used in a raw HTTP Query API, it is formatted as
    yyyy-MM-dd'T'HH:mm:ss. For example, 2019-07-01T23:59:59."""

    sli: Optional[ServiceLevelIndicator] = Field(default=UNSET, alias="Sli")
    request_based_sli: Optional[RequestBasedServiceLevelIndicator] = Field(default=UNSET, alias="RequestBasedSli")
    evaluation_type: Optional[EvaluationTypeServiceLevelObjectiveSummaryOrStr] = Field(
        default=UNSET, alias="EvaluationType"
    )
    """Displays whether this is a period-based SLO or a request-based SLO."""

    goal: Goal = Field(alias="Goal")
    burn_rate_configurations: Optional[list[BurnRateConfiguration]] = Field(
        default=UNSET, alias="BurnRateConfigurations"
    )
    """Each object in this array defines the length of the look-back window used to calculate one burn rate metric for
    this SLO. The burn rate measures how fast the service is consuming the error budget, relative to the attainment goal
    of the SLO."""

    metric_source_type: Optional[MetricSourceTypeOrStr] = Field(default=UNSET, alias="MetricSourceType")
    """Displays the SLI metric source type for this SLO. Supported types are: Service operation Service dependency
    Service CloudWatch metric AppMonitor Canary"""

    auto_investigation_enabled: Optional[bool] = Field(default=UNSET, alias="AutoInvestigationEnabled")
    """Indicates whether DevOps Agent will automatically investigate this SLO when it is breached"""


class ServiceLevelObjectiveDict(TypedDict):
    arn: str
    name: str
    description: NotRequired[str]
    created_time: str
    last_updated_time: str
    sli: NotRequired[ServiceLevelIndicatorDict]
    request_based_sli: NotRequired[RequestBasedServiceLevelIndicatorDict]
    evaluation_type: NotRequired[EvaluationTypeServiceLevelObjectiveSummaryOrStr]
    goal: GoalDict
    burn_rate_configurations: NotRequired[list[BurnRateConfigurationDict]]
    metric_source_type: NotRequired[MetricSourceTypeOrStr]
    auto_investigation_enabled: NotRequired[bool]
