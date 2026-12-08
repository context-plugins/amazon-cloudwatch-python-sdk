from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BaseScreenshot(SdkBaseModel):
    screenshot_name: str = Field(alias="ScreenshotName")
    """The name of the screenshot. This is generated the first time the canary is run after the UpdateCanary operation
    that specified for this canary to perform visual monitoring."""

    ignore_coordinates: Optional[list[str]] = Field(default=UNSET, alias="IgnoreCoordinates")
    """Coordinates that define the part of a screen to ignore during screenshot comparisons. To obtain the coordinates
    to use here, use the CloudWatch console to draw the boundaries on the screen. For more information, see Editing or
    deleting a canary"""


class BaseScreenshotDict(TypedDict):
    screenshot_name: str
    ignore_coordinates: NotRequired[list[str]]
