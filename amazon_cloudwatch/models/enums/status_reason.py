from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReason(str, Enum):
    """The reason for the status of the delivery source. A status reason of RESOURCE_DELETED indicates that the resource
    associated with the delivery source has been deleted. Note: This value is defined for selective log types."""

    RESOURCE_DELETED = "RESOURCE_DELETED"

    __str__ = str.__str__


StatusReasonOrStr: TypeAlias = Annotated[StatusReason | str, open_enum_validator(StatusReason)]
