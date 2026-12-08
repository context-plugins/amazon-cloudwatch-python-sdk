from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourcesToReplicateTag(str, Enum):
    LAMBDA_FUNCTION = "lambda-function"

    __str__ = str.__str__


ResourcesToReplicateTagOrStr: TypeAlias = Annotated[
    ResourcesToReplicateTag | str, open_enum_validator(ResourcesToReplicateTag)
]
