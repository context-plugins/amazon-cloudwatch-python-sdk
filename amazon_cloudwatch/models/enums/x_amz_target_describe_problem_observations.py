from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeProblemObservations(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_PROBLEM_OBSERVATIONS = "EC2WindowsBarleyService.DescribeProblemObservations"

    __str__ = str.__str__


XAmzTargetDescribeProblemObservationsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeProblemObservations | str, open_enum_validator(XAmzTargetDescribeProblemObservations)
]
