from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.application_signals_resource_not_found_exception import ApplicationSignalsResourceNotFoundException
from ..models.application_signals_service_quota_exceeded_exception import (
    ApplicationSignalsServiceQuotaExceededException,
)
from ..models.application_signals_throttling_exception import ApplicationSignalsThrottlingException

TagResourceAmazonCloudWatchAmazonCloudwatchApiApiVariantLlulzsErrorBody: TypeAlias = (
    ApplicationSignalsServiceQuotaExceededException
    | ApplicationSignalsResourceNotFoundException
    | ApplicationSignalsThrottlingException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _TagResourceAmazonCloudWatchAmazonCloudwatchApiApiVariantLlulzsError:
    def map(
        self, status_code: int, content: bytes
    ) -> TagResourceAmazonCloudWatchAmazonCloudwatchApiApiVariantLlulzsErrorBody:
        match status_code:
            case 402:
                return decode_json[ApplicationSignalsServiceQuotaExceededException](content)
            case 404:
                return decode_json[ApplicationSignalsResourceNotFoundException](content)
            case 429:
                return decode_json[ApplicationSignalsThrottlingException](content)
            case _:
                return RawError(status_code, content)


tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs_error_mapper: Final[
    ErrorMapper[TagResourceAmazonCloudWatchAmazonCloudwatchApiApiVariantLlulzsErrorBody]
] = _TagResourceAmazonCloudWatchAmazonCloudwatchApiApiVariantLlulzsError()
