from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListSourcesForS3TableIntegration(str, Enum):
    LOGS_20140328_LIST_SOURCES_FOR_S3_TABLE_INTEGRATION = "Logs_20140328.ListSourcesForS3TableIntegration"

    __str__ = str.__str__


XAmzTargetListSourcesForS3TableIntegrationOrStr: TypeAlias = Annotated[
    XAmzTargetListSourcesForS3TableIntegration | str, open_enum_validator(XAmzTargetListSourcesForS3TableIntegration)
]
