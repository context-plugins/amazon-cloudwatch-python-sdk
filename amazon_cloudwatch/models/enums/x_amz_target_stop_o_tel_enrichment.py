from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopOTelEnrichment(str, Enum):
    GRANITE_SERVICE_VERSION20100801_STOP_O_TEL_ENRICHMENT = "GraniteServiceVersion20100801.StopOTelEnrichment"

    __str__ = str.__str__


XAmzTargetStopOTelEnrichmentOrStr: TypeAlias = Annotated[
    XAmzTargetStopOTelEnrichment | str, open_enum_validator(XAmzTargetStopOTelEnrichment)
]
