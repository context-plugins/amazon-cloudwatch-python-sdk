from __future__ import annotations

from dataclasses import dataclass

from ..core import UrlTemplate
from .server_config import ServerConfig


@dataclass(frozen=True, slots=True)
class Server:
    config: ServerConfig

    def default(self, path: str) -> UrlTemplate:
        return self.config.default.resolve(path)

    def default_amazon_cloud_watch_alarm_mute_rule_api(self, path: str) -> UrlTemplate:
        return self.config.default_amazon_cloud_watch_alarm_mute_rule_api.resolve(path)

    def secondary(self, path: str) -> UrlTemplate:
        return self.config.secondary.resolve(path)

    def tertiary(self, path: str) -> UrlTemplate:
        return self.config.tertiary.resolve(path)

    def quaternary(self, path: str) -> UrlTemplate:
        return self.config.quaternary.resolve(path)

    def default_amazon_cloud_watch_application_api(self, path: str) -> UrlTemplate:
        return self.config.default_amazon_cloud_watch_application_api.resolve(path)

    def default_amazon_cloud_watch_appmonitor_api(self, path: str) -> UrlTemplate:
        return self.config.default_amazon_cloud_watch_appmonitor_api.resolve(path)

    def default_amazon_cloud_watch_monitors_api(self, path: str) -> UrlTemplate:
        return self.config.default_amazon_cloud_watch_monitors_api.resolve(path)
