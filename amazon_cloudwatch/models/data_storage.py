from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cw_log import CwLog, CwLogDict


class DataStorage(SdkBaseModel):
    cw_log: Optional[CwLog] = Field(default=UNSET, alias="CwLog")


class DataStorageDict(TypedDict):
    cw_log: NotRequired[CwLogDict]
