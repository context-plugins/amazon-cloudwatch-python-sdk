from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Distribution(str, Enum):
    RANDOM = "Random"
    BY_LOG_STREAM = "ByLogStream"

    __str__ = str.__str__


DistributionOrStr: TypeAlias = Annotated[Distribution | str, open_enum_validator(Distribution)]
