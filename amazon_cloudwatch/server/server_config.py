from __future__ import annotations

from typing import TypeAlias

from pydantic import BaseModel, ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UrlTemplate, param


class DefaultConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://logs.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAmazonCloudWatchAlarmMuteRuleApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://monitoring.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAmazonCloudWatchAlarmMuteRuleApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class SecondaryConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://synthetics.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class SecondaryConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class TertiaryConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://oam.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class TertiaryConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class QuaternaryConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://application-signals.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class QuaternaryConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAmazonCloudWatchApplicationApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://applicationinsights.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAmazonCloudWatchApplicationApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAmazonCloudWatchAppmonitorApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://rum.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAmazonCloudWatchAppmonitorApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAmazonCloudWatchMonitorsApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://internetmonitor.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAmazonCloudWatchMonitorsApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class ServerConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    default: DefaultConfig = Field(default_factory=DefaultConfig)
    default_amazon_cloud_watch_alarm_mute_rule_api: DefaultAmazonCloudWatchAlarmMuteRuleApiConfig = Field(
        default_factory=DefaultAmazonCloudWatchAlarmMuteRuleApiConfig
    )
    secondary: SecondaryConfig = Field(default_factory=SecondaryConfig)
    tertiary: TertiaryConfig = Field(default_factory=TertiaryConfig)
    quaternary: QuaternaryConfig = Field(default_factory=QuaternaryConfig)
    default_amazon_cloud_watch_application_api: DefaultAmazonCloudWatchApplicationApiConfig = Field(
        default_factory=DefaultAmazonCloudWatchApplicationApiConfig
    )
    default_amazon_cloud_watch_appmonitor_api: DefaultAmazonCloudWatchAppmonitorApiConfig = Field(
        default_factory=DefaultAmazonCloudWatchAppmonitorApiConfig
    )
    default_amazon_cloud_watch_monitors_api: DefaultAmazonCloudWatchMonitorsApiConfig = Field(
        default_factory=DefaultAmazonCloudWatchMonitorsApiConfig
    )

    @classmethod
    def coerce(cls, value: ServerConfigOrDict | None) -> ServerConfig:
        if isinstance(value, cls):
            return value
        return cls.model_validate(value if value is not None else {})


class ServerConfigDict(TypedDict):
    default: NotRequired[DefaultConfigDict]
    default_amazon_cloud_watch_alarm_mute_rule_api: NotRequired[DefaultAmazonCloudWatchAlarmMuteRuleApiConfigDict]
    secondary: NotRequired[SecondaryConfigDict]
    tertiary: NotRequired[TertiaryConfigDict]
    quaternary: NotRequired[QuaternaryConfigDict]
    default_amazon_cloud_watch_application_api: NotRequired[DefaultAmazonCloudWatchApplicationApiConfigDict]
    default_amazon_cloud_watch_appmonitor_api: NotRequired[DefaultAmazonCloudWatchAppmonitorApiConfigDict]
    default_amazon_cloud_watch_monitors_api: NotRequired[DefaultAmazonCloudWatchMonitorsApiConfigDict]


ServerConfigOrDict: TypeAlias = ServerConfig | ServerConfigDict
