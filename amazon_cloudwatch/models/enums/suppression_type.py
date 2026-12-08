from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SuppressionType(str, Enum):
    """Use this to specify whether the suppression to be temporary or infinite. If you specify LIMITED, you must also
    specify a suppressionPeriod. If you specify INFINITE, any value for suppressionPeriod is ignored."""

    LIMITED = "LIMITED"
    INFINITE = "INFINITE"

    __str__ = str.__str__


SuppressionTypeOrStr: TypeAlias = Annotated[SuppressionType | str, open_enum_validator(SuppressionType)]
