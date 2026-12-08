from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LogsEntity(SdkBaseModel):
    key_attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="keyAttributes")
    """The attributes of the entity which identify the specific entity, as a list of key-value pairs. Entities with the
    same keyAttributes are considered to be the same entity. There are five allowed attributes (key names): Type,
    ResourceType, Identifier Name, and Environment. For details about how to use the key attributes, see How to add
    related information to telemetry in the CloudWatch User Guide."""

    attributes: Optional[dict[str, str]] = UNSET
    """Additional attributes of the entity that are not used to specify the identity of the entity. A list of key-value
    pairs. For details about how to use the attributes, see How to add related information to telemetry in the
    CloudWatch User Guide."""


class LogsEntityDict(TypedDict):
    key_attributes: NotRequired[dict[str, str]]
    attributes: NotRequired[dict[str, str]]
