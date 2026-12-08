from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetMetricWidgetImage(str, Enum):
    GRANITE_SERVICE_VERSION20100801_GET_METRIC_WIDGET_IMAGE = "GraniteServiceVersion20100801.GetMetricWidgetImage"

    __str__ = str.__str__


XAmzTargetGetMetricWidgetImageOrStr: TypeAlias = Annotated[
    XAmzTargetGetMetricWidgetImage | str, open_enum_validator(XAmzTargetGetMetricWidgetImage)
]
