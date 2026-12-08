from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisassociateKmsKey(str, Enum):
    LOGS_20140328_DISASSOCIATE_KMS_KEY = "Logs_20140328.DisassociateKmsKey"

    __str__ = str.__str__


XAmzTargetDisassociateKmsKeyOrStr: TypeAlias = Annotated[
    XAmzTargetDisassociateKmsKey | str, open_enum_validator(XAmzTargetDisassociateKmsKey)
]
