from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupingIdentifier(SdkBaseModel):
    key: Optional[str] = UNSET
    """The key that identifies the grouping characteristic. The format of the key uses dot notation. Examples are,
    dataSource.Name, dataSource.Type, and dataSource.Format."""

    value: Optional[str] = UNSET
    """The value associated with the grouping characteristic. Examples are amazon_vpc, flow, and OCSF."""


class GroupingIdentifierDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
