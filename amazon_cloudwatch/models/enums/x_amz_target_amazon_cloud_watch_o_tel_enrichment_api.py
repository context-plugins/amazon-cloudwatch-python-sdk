from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchOTelEnrichmentApi(str, Enum):
    GRANITE_SERVICE_VERSION20100801_GET_O_TEL_ENRICHMENT = "GraniteServiceVersion20100801.GetOTelEnrichment"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchOTelEnrichmentApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchOTelEnrichmentApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchOTelEnrichmentApi)
]
