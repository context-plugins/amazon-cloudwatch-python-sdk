from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartOTelEnrichment(str, Enum):
    GRANITE_SERVICE_VERSION20100801_START_O_TEL_ENRICHMENT = "GraniteServiceVersion20100801.StartOTelEnrichment"

    __str__ = str.__str__


XAmzTargetStartOTelEnrichmentOrStr: TypeAlias = Annotated[
    XAmzTargetStartOTelEnrichment | str, open_enum_validator(XAmzTargetStartOTelEnrichment)
]
