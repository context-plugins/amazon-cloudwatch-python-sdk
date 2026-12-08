from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecommendationType(str, Enum):
    """The recommended configuration type."""

    INFRA_ONLY = "INFRA_ONLY"
    WORKLOAD_ONLY = "WORKLOAD_ONLY"
    ALL = "ALL"

    __str__ = str.__str__


RecommendationTypeOrStr: TypeAlias = Annotated[RecommendationType | str, open_enum_validator(RecommendationType)]
