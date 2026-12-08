from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeInsightRules(str, Enum):
    GRANITE_SERVICE_VERSION20100801_DESCRIBE_INSIGHT_RULES = "GraniteServiceVersion20100801.DescribeInsightRules"

    __str__ = str.__str__


XAmzTargetDescribeInsightRulesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeInsightRules | str, open_enum_validator(XAmzTargetDescribeInsightRules)
]
