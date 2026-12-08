from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.application_signals_resource_not_found_exception import ApplicationSignalsResourceNotFoundException
from ..models.application_signals_throttling_exception import ApplicationSignalsThrottlingException

UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiPostErrorBody: TypeAlias = (
    ApplicationSignalsResourceNotFoundException | ApplicationSignalsThrottlingException | RawError
)


@dataclass(frozen=True, slots=True)
class _UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiPostError:
    def map(self, status_code: int, content: bytes) -> UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiPostErrorBody:
        match status_code:
            case 404:
                return decode_json[ApplicationSignalsResourceNotFoundException](content)
            case 429:
                return decode_json[ApplicationSignalsThrottlingException](content)
            case _:
                return RawError(status_code, content)


untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post_error_mapper: Final[
    ErrorMapper[UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiPostErrorBody]
] = _UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiPostError()
