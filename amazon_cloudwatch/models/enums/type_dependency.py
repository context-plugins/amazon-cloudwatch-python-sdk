from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDependency(str, Enum):
    """The type of dependency. Valid value is LambdaLayer."""

    LAMBDA_LAYER = "LambdaLayer"

    __str__ = str.__str__


TypeDependencyOrStr: TypeAlias = Annotated[TypeDependency | str, open_enum_validator(TypeDependency)]
