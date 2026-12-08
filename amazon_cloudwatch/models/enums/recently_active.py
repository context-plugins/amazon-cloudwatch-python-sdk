from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecentlyActive(str, Enum):
    """To filter the results to show only metrics that have had data points published in the past three hours, specify
    this parameter with a value of PT3H. This is the only valid value for this parameter. The results that are returned
    are an approximation of the value you specify. There is a low probability that the returned results include metrics
    with last published data as much as 50 minutes more than the specified time interval."""

    PT3_H = "PT3H"

    __str__ = str.__str__


RecentlyActiveOrStr: TypeAlias = Annotated[RecentlyActive | str, open_enum_validator(RecentlyActive)]
