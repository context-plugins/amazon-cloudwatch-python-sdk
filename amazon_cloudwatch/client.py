from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.account_policy_api import AccountPolicyApi
from .apis.alarm_mute_rule import AlarmMuteRule
from .apis.alarms import Alarms
from .apis.amazon_cloudwatch_api import AmazonCloudwatchApi
from .apis.anomaly_detector_api import AnomalyDetectorApi
from .apis.application import Application
from .apis.appmonitor_api import AppmonitorApi
from .apis.canary_api import CanaryApi
from .apis.component import Component
from .apis.dashboards import Dashboards
from .apis.data_protection_policy import DataProtectionPolicy
from .apis.delivery_api import DeliveryApi
from .apis.delivery_destination_api import DeliveryDestinationApi
from .apis.delivery_destination_policy import DeliveryDestinationPolicy
from .apis.delivery_source_api import DeliverySourceApi
from .apis.destination_api import DestinationApi
from .apis.export_task_api import ExportTaskApi
from .apis.group_api import GroupApi
from .apis.import_task import ImportTask
from .apis.index_policy_api import IndexPolicyApi
from .apis.insight_rule_api import InsightRuleApi
from .apis.integration import Integration
from .apis.log_anomaly_detector import LogAnomalyDetector
from .apis.log_group_api import LogGroupApi
from .apis.log_pattern_api import LogPatternApi
from .apis.log_stream_api import LogStreamApi
from .apis.lookup_table_api import LookupTableApi
from .apis.metric_filter_api import MetricFilterApi
from .apis.metric_stream import MetricStream
from .apis.metrics import Metrics
from .apis.metricsdestination import Metricsdestination
from .apis.monitors import Monitors
from .apis.o_tel_enrichment import OTelEnrichment
from .apis.operations import Operations
from .apis.policy_api import PolicyApi
from .apis.problem_api import ProblemApi
from .apis.query import Query
from .apis.query_definition_api import QueryDefinitionApi
from .apis.resource_metrics_configuration_api import ResourceMetricsConfigurationApi
from .apis.resource_policy_api import ResourcePolicyApi
from .apis.scheduled_query import ScheduledQuery
from .apis.slo import Slo
from .apis.source_api import SourceApi
from .apis.subscription_filter_api import SubscriptionFilterApi
from .apis.syslog_configuration_api import SyslogConfigurationApi
from .apis.transformer import Transformer
from .apis.workload_api import WorkloadApi
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonCloudwatchClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonCloudwatchClient(BaseAmazonCloudwatchClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonCloudwatchClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_CLOUDWATCH_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def account_policy_api(self) -> AccountPolicyApi:
        return AccountPolicyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def alarm_mute_rule(self) -> AlarmMuteRule:
        return AlarmMuteRule(self._raw_client, self._server, self._auth)

    @cached_property
    def alarms(self) -> Alarms:
        return Alarms(self._raw_client, self._server, self._auth)

    @cached_property
    def amazon_cloudwatch_api(self) -> AmazonCloudwatchApi:
        return AmazonCloudwatchApi(self._raw_client, self._server, self._auth)

    @cached_property
    def anomaly_detector_api(self) -> AnomalyDetectorApi:
        return AnomalyDetectorApi(self._raw_client, self._server, self._auth)

    @cached_property
    def application(self) -> Application:
        return Application(self._raw_client, self._server, self._auth)

    @cached_property
    def appmonitor_api(self) -> AppmonitorApi:
        return AppmonitorApi(self._raw_client, self._server, self._auth)

    @cached_property
    def canary_api(self) -> CanaryApi:
        return CanaryApi(self._raw_client, self._server, self._auth)

    @cached_property
    def component(self) -> Component:
        return Component(self._raw_client, self._server, self._auth)

    @cached_property
    def dashboards(self) -> Dashboards:
        return Dashboards(self._raw_client, self._server, self._auth)

    @cached_property
    def data_protection_policy(self) -> DataProtectionPolicy:
        return DataProtectionPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def delivery_api(self) -> DeliveryApi:
        return DeliveryApi(self._raw_client, self._server, self._auth)

    @cached_property
    def delivery_destination_api(self) -> DeliveryDestinationApi:
        return DeliveryDestinationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def delivery_destination_policy(self) -> DeliveryDestinationPolicy:
        return DeliveryDestinationPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def delivery_source_api(self) -> DeliverySourceApi:
        return DeliverySourceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def destination_api(self) -> DestinationApi:
        return DestinationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def export_task_api(self) -> ExportTaskApi:
        return ExportTaskApi(self._raw_client, self._server, self._auth)

    @cached_property
    def group_api(self) -> GroupApi:
        return GroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def import_task(self) -> ImportTask:
        return ImportTask(self._raw_client, self._server, self._auth)

    @cached_property
    def index_policy_api(self) -> IndexPolicyApi:
        return IndexPolicyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def insight_rule_api(self) -> InsightRuleApi:
        return InsightRuleApi(self._raw_client, self._server, self._auth)

    @cached_property
    def integration(self) -> Integration:
        return Integration(self._raw_client, self._server, self._auth)

    @cached_property
    def log_anomaly_detector(self) -> LogAnomalyDetector:
        return LogAnomalyDetector(self._raw_client, self._server, self._auth)

    @cached_property
    def log_group_api(self) -> LogGroupApi:
        return LogGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def log_pattern_api(self) -> LogPatternApi:
        return LogPatternApi(self._raw_client, self._server, self._auth)

    @cached_property
    def log_stream_api(self) -> LogStreamApi:
        return LogStreamApi(self._raw_client, self._server, self._auth)

    @cached_property
    def lookup_table_api(self) -> LookupTableApi:
        return LookupTableApi(self._raw_client, self._server, self._auth)

    @cached_property
    def metric_filter_api(self) -> MetricFilterApi:
        return MetricFilterApi(self._raw_client, self._server, self._auth)

    @cached_property
    def metric_stream(self) -> MetricStream:
        return MetricStream(self._raw_client, self._server, self._auth)

    @cached_property
    def metrics(self) -> Metrics:
        return Metrics(self._raw_client, self._server, self._auth)

    @cached_property
    def metricsdestination(self) -> Metricsdestination:
        return Metricsdestination(self._raw_client, self._server, self._auth)

    @cached_property
    def monitors(self) -> Monitors:
        return Monitors(self._raw_client, self._server, self._auth)

    @cached_property
    def o_tel_enrichment(self) -> OTelEnrichment:
        return OTelEnrichment(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def policy_api(self) -> PolicyApi:
        return PolicyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def problem_api(self) -> ProblemApi:
        return ProblemApi(self._raw_client, self._server, self._auth)

    @cached_property
    def query(self) -> Query:
        return Query(self._raw_client, self._server, self._auth)

    @cached_property
    def query_definition_api(self) -> QueryDefinitionApi:
        return QueryDefinitionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def resource_metrics_configuration_api(self) -> ResourceMetricsConfigurationApi:
        return ResourceMetricsConfigurationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def resource_policy_api(self) -> ResourcePolicyApi:
        return ResourcePolicyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def scheduled_query(self) -> ScheduledQuery:
        return ScheduledQuery(self._raw_client, self._server, self._auth)

    @cached_property
    def slo(self) -> Slo:
        return Slo(self._raw_client, self._server, self._auth)

    @cached_property
    def source_api(self) -> SourceApi:
        return SourceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def subscription_filter_api(self) -> SubscriptionFilterApi:
        return SubscriptionFilterApi(self._raw_client, self._server, self._auth)

    @cached_property
    def syslog_configuration_api(self) -> SyslogConfigurationApi:
        return SyslogConfigurationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transformer(self) -> Transformer:
        return Transformer(self._raw_client, self._server, self._auth)

    @cached_property
    def workload_api(self) -> WorkloadApi:
        return WorkloadApi(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonCloudwatchClient
