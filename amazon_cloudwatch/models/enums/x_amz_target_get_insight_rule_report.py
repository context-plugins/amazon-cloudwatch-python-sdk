from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetInsightRuleReport(str, Enum):
    GRANITE_SERVICE_VERSION20100801_GET_INSIGHT_RULE_REPORT = "GraniteServiceVersion20100801.GetInsightRuleReport"

    __str__ = str.__str__


XAmzTargetGetInsightRuleReportOrStr: TypeAlias = Annotated[
    XAmzTargetGetInsightRuleReport | str, open_enum_validator(XAmzTargetGetInsightRuleReport)
]
