from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RunType(str, Enum):
    """When you provide RunType=CANARY_RUN and dryRunId, you will get an exception When a value is not provided for
    RunType, the default value is CANARY_RUN When CANARY_RUN is provided, all canary runs excluding dry runs are
    returned When DRY_RUN is provided, all dry runs excluding canary runs are returned"""

    CANARY_RUN = "CANARY_RUN"
    DRY_RUN = "DRY_RUN"

    __str__ = str.__str__


RunTypeOrStr: TypeAlias = Annotated[RunType | str, open_enum_validator(RunType)]
