from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisassociateDatasetKmsKey(str, Enum):
    GRANITE_SERVICE_VERSION20100801_DISASSOCIATE_DATASET_KMS_KEY = "GraniteServiceVersion20100801.DisassociateDatasetKmsKey"

    __str__ = str.__str__


XAmzTargetDisassociateDatasetKmsKeyOrStr: TypeAlias = Annotated[
    XAmzTargetDisassociateDatasetKmsKey | str, open_enum_validator(XAmzTargetDisassociateDatasetKmsKey)
]
