from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcConfigOutput(SdkBaseModel):
    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The IDs of the VPC where this canary is to run."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """The IDs of the subnets where this canary is to run."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """The IDs of the security groups for this canary."""

    ipv6_allowed_for_dual_stack: Optional[bool] = Field(default=UNSET, alias="Ipv6AllowedForDualStack")
    """Indicates whether this canary allows outbound IPv6 traffic if it is connected to dual-stack subnets."""


class VpcConfigOutputDict(TypedDict):
    vpc_id: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    security_group_ids: NotRequired[list[str]]
    ipv6_allowed_for_dual_stack: NotRequired[bool]
