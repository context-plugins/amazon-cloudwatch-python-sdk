from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ParseCloudfront(SdkBaseModel):
    source: Optional[str] = UNSET
    """Omit this parameter and the whole log message will be processed by this processor. No other value than @message
    is allowed for source."""


class ParseCloudfrontDict(TypedDict):
    source: NotRequired[str]
