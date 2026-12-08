from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceDependenciesRequest(SdkBaseModel):
    key_attributes: dict[str, str] = Field(alias="KeyAttributes")
    """Use this field to specify which service you want to retrieve information for. You must specify at least the Type,
    Name, and Environment attributes. This is a string-to-string map. It can include the following fields. Type
    designates the type of object this is. ResourceType specifies the type of the resource. This field is used only when
    the value of the Type field is Resource or AWS::Resource. Name specifies the name of the object. This is used only
    if the value of the Type field is Service, RemoteService, or AWS::Service. Identifier identifies the resource
    objects of this resource. This is us"""


class ServiceDependenciesRequestDict(TypedDict):
    key_attributes: dict[str, str]
