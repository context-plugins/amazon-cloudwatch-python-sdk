from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutInsightRule(str, Enum):
    GRANITE_SERVICE_VERSION20100801_PUT_INSIGHT_RULE = "GraniteServiceVersion20100801.PutInsightRule"

    __str__ = str.__str__


XAmzTargetPutInsightRuleOrStr: TypeAlias = Annotated[
    XAmzTargetPutInsightRule | str, open_enum_validator(XAmzTargetPutInsightRule)
]
