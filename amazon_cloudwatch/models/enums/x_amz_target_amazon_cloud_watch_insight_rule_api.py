from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchInsightRuleApi(str, Enum):
    GRANITE_SERVICE_VERSION20100801_DELETE_INSIGHT_RULES = "GraniteServiceVersion20100801.DeleteInsightRules"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchInsightRuleApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchInsightRuleApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchInsightRuleApi)
]
