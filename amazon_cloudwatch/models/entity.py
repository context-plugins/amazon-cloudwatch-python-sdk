from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Entity(SdkBaseModel):
    key_attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="KeyAttributes")
    """The attributes of the entity which identify the specific entity, as a list of key-value pairs. Entities with the
    same KeyAttributes are considered to be the same entity. For an entity to be valid, the KeyAttributes must exist and
    be formatted correctly. There are five allowed attributes (key names): Type, ResourceType, Identifier, Name, and
    Environment. For details about how to use the key attributes to specify an entity, see How to add related
    information to telemetry in the CloudWatch User Guide."""

    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """Additional attributes of the entity that are not used to specify the identity of the entity. A list of key-value
    pairs. For details about how to use the attributes, see How to add related information to telemetry in the
    CloudWatch User Guide."""


class EntityDict(TypedDict):
    key_attributes: NotRequired[dict[str, str]]
    attributes: NotRequired[dict[str, str]]
