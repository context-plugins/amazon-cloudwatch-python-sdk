from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisableInsightRules(str, Enum):
    GRANITE_SERVICE_VERSION20100801_DISABLE_INSIGHT_RULES = "GraniteServiceVersion20100801.DisableInsightRules"

    __str__ = str.__str__


XAmzTargetDisableInsightRulesOrStr: TypeAlias = Annotated[
    XAmzTargetDisableInsightRules | str, open_enum_validator(XAmzTargetDisableInsightRules)
]
