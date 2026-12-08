from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisassociateSourceFromS3TableIntegration(str, Enum):
    LOGS_20140328_DISASSOCIATE_SOURCE_FROM_S3_TABLE_INTEGRATION = "Logs_20140328.DisassociateSourceFromS3TableIntegration"

    __str__ = str.__str__


XAmzTargetDisassociateSourceFromS3TableIntegrationOrStr: TypeAlias = Annotated[
    XAmzTargetDisassociateSourceFromS3TableIntegration | str,
    open_enum_validator(XAmzTargetDisassociateSourceFromS3TableIntegration),
]
