from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventSource(str, Enum):
    """Specify the service or process that produces the log events that will be converted with this processor."""

    CLOUD_TRAIL = "CloudTrail"
    ROUTE53_RESOLVER = "Route53Resolver"
    VPC_FLOW = "VPCFlow"
    EKS_AUDIT = "EKSAudit"
    AWSWAF = "AWSWAF"

    __str__ = str.__str__


EventSourceOrStr: TypeAlias = Annotated[EventSource | str, open_enum_validator(EventSource)]
