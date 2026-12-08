from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAssociateKmsKey(str, Enum):
    LOGS_20140328_ASSOCIATE_KMS_KEY = "Logs_20140328.AssociateKmsKey"

    __str__ = str.__str__


XAmzTargetAssociateKmsKeyOrStr: TypeAlias = Annotated[
    XAmzTargetAssociateKmsKey | str, open_enum_validator(XAmzTargetAssociateKmsKey)
]
