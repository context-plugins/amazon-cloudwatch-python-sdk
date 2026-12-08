from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException
from ..models.conflict_exception import ConflictException
from ..models.internal_failure_exception import InternalFailureException
from ..models.not_found_exception import NotFoundException
from ..models.too_many_requests_exception import TooManyRequestsException

ListTagsForResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody: TypeAlias = (
    BadRequestException
    | NotFoundException
    | ConflictException
    | TooManyRequestsException
    | InternalFailureException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListTagsForResourceAmazonCloudWatchAmazonCloudwatchApiApiError:
    def map(
        self, status_code: int, content: bytes
    ) -> ListTagsForResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case 404:
                return decode_json[NotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 429:
                return decode_json[TooManyRequestsException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case _:
                return RawError(status_code, content)


list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error_mapper: Final[
    ErrorMapper[ListTagsForResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody]
] = _ListTagsForResourceAmazonCloudWatchAmazonCloudwatchApiApiError()
