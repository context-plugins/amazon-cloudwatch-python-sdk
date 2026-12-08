from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateOTelEnrichment(str, Enum):
    GRANITE_SERVICE_VERSION20100801_UPDATE_O_TEL_ENRICHMENT = "GraniteServiceVersion20100801.UpdateOTelEnrichment"

    __str__ = str.__str__


XAmzTargetUpdateOTelEnrichmentOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateOTelEnrichment | str, open_enum_validator(XAmzTargetUpdateOTelEnrichment)
]
