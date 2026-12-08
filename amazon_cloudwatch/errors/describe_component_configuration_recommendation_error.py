from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeComponentConfigurationRecommendationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeComponentConfigurationRecommendationError:
    def map(self, status_code: int, content: bytes) -> DescribeComponentConfigurationRecommendationErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_component_configuration_recommendation_error_mapper: Final[
    ErrorMapper[DescribeComponentConfigurationRecommendationErrorBody]
] = _DescribeComponentConfigurationRecommendationError()
