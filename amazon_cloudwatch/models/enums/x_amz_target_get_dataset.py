from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDataset(str, Enum):
    GRANITE_SERVICE_VERSION20100801_GET_DATASET = "GraniteServiceVersion20100801.GetDataset"

    __str__ = str.__str__


XAmzTargetGetDatasetOrStr: TypeAlias = Annotated[XAmzTargetGetDataset | str, open_enum_validator(XAmzTargetGetDataset)]
