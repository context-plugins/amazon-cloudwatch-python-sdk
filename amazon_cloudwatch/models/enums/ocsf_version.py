from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OcsfVersion(str, Enum):
    """Specify which version of the OCSF schema to use for the transformed log events."""

    V1_1 = "V1.1"
    V1_5 = "V1.5"

    __str__ = str.__str__


OcsfVersionOrStr: TypeAlias = Annotated[OcsfVersion | str, open_enum_validator(OcsfVersion)]
