from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonCloudWatchOTelEnrichmentApi(str, Enum):
    """The status of OTel enrichment for the account. Valid values are Running (enrichment is enabled) and Stopped
    (enrichment is disabled)."""

    RUNNING = "Running"
    STOPPED = "Stopped"

    __str__ = str.__str__


StatusAmazonCloudWatchOTelEnrichmentApiOrStr: TypeAlias = Annotated[
    StatusAmazonCloudWatchOTelEnrichmentApi | str, open_enum_validator(StatusAmazonCloudWatchOTelEnrichmentApi)
]
