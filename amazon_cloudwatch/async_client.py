from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.account_policy_api import AsyncAccountPolicyApi
from .apis.alarm_mute_rule import AsyncAlarmMuteRule
from .apis.alarms import AsyncAlarms
from .apis.amazon_cloudwatch_api import AsyncAmazonCloudwatchApi
from .apis.anomaly_detector_api import AsyncAnomalyDetectorApi
from .apis.application import AsyncApplication
from .apis.appmonitor_api import AsyncAppmonitorApi
from .apis.canary_api import AsyncCanaryApi
from .apis.component import AsyncComponent
from .apis.dashboards import AsyncDashboards
from .apis.data_protection_policy import AsyncDataProtectionPolicy
from .apis.delivery_api import AsyncDeliveryApi
from .apis.delivery_destination_api import AsyncDeliveryDestinationApi
from .apis.delivery_destination_policy import AsyncDeliveryDestinationPolicy
from .apis.delivery_source_api import AsyncDeliverySourceApi
from .apis.destination_api import AsyncDestinationApi
from .apis.export_task_api import AsyncExportTaskApi
from .apis.group_api import AsyncGroupApi
from .apis.import_task import AsyncImportTask
from .apis.index_policy_api import AsyncIndexPolicyApi
from .apis.insight_rule_api import AsyncInsightRuleApi
from .apis.integration import AsyncIntegration
from .apis.log_anomaly_detector import AsyncLogAnomalyDetector
from .apis.log_group_api import AsyncLogGroupApi
from .apis.log_pattern_api import AsyncLogPatternApi
from .apis.log_stream_api import AsyncLogStreamApi
from .apis.lookup_table_api import AsyncLookupTableApi
from .apis.metric_filter_api import AsyncMetricFilterApi
from .apis.metric_stream import AsyncMetricStream
from .apis.metrics import AsyncMetrics
from .apis.metricsdestination import AsyncMetricsdestination
from .apis.monitors import AsyncMonitors
from .apis.o_tel_enrichment import AsyncOTelEnrichment
from .apis.operations import AsyncOperations
from .apis.policy_api import AsyncPolicyApi
from .apis.problem_api import AsyncProblemApi
from .apis.query import AsyncQuery
from .apis.query_definition_api import AsyncQueryDefinitionApi
from .apis.resource_metrics_configuration_api import AsyncResourceMetricsConfigurationApi
from .apis.resource_policy_api import AsyncResourcePolicyApi
from .apis.scheduled_query import AsyncScheduledQuery
from .apis.slo import AsyncSlo
from .apis.source_api import AsyncSourceApi
from .apis.subscription_filter_api import AsyncSubscriptionFilterApi
from .apis.syslog_configuration_api import AsyncSyslogConfigurationApi
from .apis.transformer import AsyncTransformer
from .apis.workload_api import AsyncWorkloadApi
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonCloudwatchClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonCloudwatchClient(BaseAmazonCloudwatchClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def account_policy_api(self) -> AsyncAccountPolicyApi:
        return AsyncAccountPolicyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def alarm_mute_rule(self) -> AsyncAlarmMuteRule:
        return AsyncAlarmMuteRule(self._raw_client, self._server, self._auth)

    @cached_property
    def alarms(self) -> AsyncAlarms:
        return AsyncAlarms(self._raw_client, self._server, self._auth)

    @cached_property
    def amazon_cloudwatch_api(self) -> AsyncAmazonCloudwatchApi:
        return AsyncAmazonCloudwatchApi(self._raw_client, self._server, self._auth)

    @cached_property
    def anomaly_detector_api(self) -> AsyncAnomalyDetectorApi:
        return AsyncAnomalyDetectorApi(self._raw_client, self._server, self._auth)

    @cached_property
    def application(self) -> AsyncApplication:
        return AsyncApplication(self._raw_client, self._server, self._auth)

    @cached_property
    def appmonitor_api(self) -> AsyncAppmonitorApi:
        return AsyncAppmonitorApi(self._raw_client, self._server, self._auth)

    @cached_property
    def canary_api(self) -> AsyncCanaryApi:
        return AsyncCanaryApi(self._raw_client, self._server, self._auth)

    @cached_property
    def component(self) -> AsyncComponent:
        return AsyncComponent(self._raw_client, self._server, self._auth)

    @cached_property
    def dashboards(self) -> AsyncDashboards:
        return AsyncDashboards(self._raw_client, self._server, self._auth)

    @cached_property
    def data_protection_policy(self) -> AsyncDataProtectionPolicy:
        return AsyncDataProtectionPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def delivery_api(self) -> AsyncDeliveryApi:
        return AsyncDeliveryApi(self._raw_client, self._server, self._auth)

    @cached_property
    def delivery_destination_api(self) -> AsyncDeliveryDestinationApi:
        return AsyncDeliveryDestinationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def delivery_destination_policy(self) -> AsyncDeliveryDestinationPolicy:
        return AsyncDeliveryDestinationPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def delivery_source_api(self) -> AsyncDeliverySourceApi:
        return AsyncDeliverySourceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def destination_api(self) -> AsyncDestinationApi:
        return AsyncDestinationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def export_task_api(self) -> AsyncExportTaskApi:
        return AsyncExportTaskApi(self._raw_client, self._server, self._auth)

    @cached_property
    def group_api(self) -> AsyncGroupApi:
        return AsyncGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def import_task(self) -> AsyncImportTask:
        return AsyncImportTask(self._raw_client, self._server, self._auth)

    @cached_property
    def index_policy_api(self) -> AsyncIndexPolicyApi:
        return AsyncIndexPolicyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def insight_rule_api(self) -> AsyncInsightRuleApi:
        return AsyncInsightRuleApi(self._raw_client, self._server, self._auth)

    @cached_property
    def integration(self) -> AsyncIntegration:
        return AsyncIntegration(self._raw_client, self._server, self._auth)

    @cached_property
    def log_anomaly_detector(self) -> AsyncLogAnomalyDetector:
        return AsyncLogAnomalyDetector(self._raw_client, self._server, self._auth)

    @cached_property
    def log_group_api(self) -> AsyncLogGroupApi:
        return AsyncLogGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def log_pattern_api(self) -> AsyncLogPatternApi:
        return AsyncLogPatternApi(self._raw_client, self._server, self._auth)

    @cached_property
    def log_stream_api(self) -> AsyncLogStreamApi:
        return AsyncLogStreamApi(self._raw_client, self._server, self._auth)

    @cached_property
    def lookup_table_api(self) -> AsyncLookupTableApi:
        return AsyncLookupTableApi(self._raw_client, self._server, self._auth)

    @cached_property
    def metric_filter_api(self) -> AsyncMetricFilterApi:
        return AsyncMetricFilterApi(self._raw_client, self._server, self._auth)

    @cached_property
    def metric_stream(self) -> AsyncMetricStream:
        return AsyncMetricStream(self._raw_client, self._server, self._auth)

    @cached_property
    def metrics(self) -> AsyncMetrics:
        return AsyncMetrics(self._raw_client, self._server, self._auth)

    @cached_property
    def metricsdestination(self) -> AsyncMetricsdestination:
        return AsyncMetricsdestination(self._raw_client, self._server, self._auth)

    @cached_property
    def monitors(self) -> AsyncMonitors:
        return AsyncMonitors(self._raw_client, self._server, self._auth)

    @cached_property
    def o_tel_enrichment(self) -> AsyncOTelEnrichment:
        return AsyncOTelEnrichment(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def policy_api(self) -> AsyncPolicyApi:
        return AsyncPolicyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def problem_api(self) -> AsyncProblemApi:
        return AsyncProblemApi(self._raw_client, self._server, self._auth)

    @cached_property
    def query(self) -> AsyncQuery:
        return AsyncQuery(self._raw_client, self._server, self._auth)

    @cached_property
    def query_definition_api(self) -> AsyncQueryDefinitionApi:
        return AsyncQueryDefinitionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def resource_metrics_configuration_api(self) -> AsyncResourceMetricsConfigurationApi:
        return AsyncResourceMetricsConfigurationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def resource_policy_api(self) -> AsyncResourcePolicyApi:
        return AsyncResourcePolicyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def scheduled_query(self) -> AsyncScheduledQuery:
        return AsyncScheduledQuery(self._raw_client, self._server, self._auth)

    @cached_property
    def slo(self) -> AsyncSlo:
        return AsyncSlo(self._raw_client, self._server, self._auth)

    @cached_property
    def source_api(self) -> AsyncSourceApi:
        return AsyncSourceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def subscription_filter_api(self) -> AsyncSubscriptionFilterApi:
        return AsyncSubscriptionFilterApi(self._raw_client, self._server, self._auth)

    @cached_property
    def syslog_configuration_api(self) -> AsyncSyslogConfigurationApi:
        return AsyncSyslogConfigurationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transformer(self) -> AsyncTransformer:
        return AsyncTransformer(self._raw_client, self._server, self._auth)

    @cached_property
    def workload_api(self) -> AsyncWorkloadApi:
        return AsyncWorkloadApi(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonCloudwatchClient
