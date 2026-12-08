from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecordField(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name to use when specifying this record field in a CreateDelivery or UpdateDeliveryConfiguration
    operation."""

    mandatory: Optional[bool] = UNSET
    """If this is true, the record field must be present in the recordFields parameter provided to a CreateDelivery or
    UpdateDeliveryConfiguration operation."""


class RecordFieldDict(TypedDict):
    name: NotRequired[str]
    mandatory: NotRequired[bool]
