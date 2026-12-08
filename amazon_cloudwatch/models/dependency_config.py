from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DependencyConfig(SdkBaseModel):
    dependency_key_attributes: dict[str, str] = Field(alias="DependencyKeyAttributes")
    """This is a string-to-string map. It can include the following fields. Type designates the type of object this is.
    ResourceType specifies the type of the resource. This field is used only when the value of the Type field is
    Resource or AWS::Resource. Name specifies the name of the object. This is used only if the value of the Type field
    is Service, RemoteService, or AWS::Service. Identifier identifies the resource objects of this resource. This is
    used only if the value of the Type field is Resource or AWS::Resource. Environment specifies the location where this
    object is hosted, or what it belo"""

    dependency_operation_name: str = Field(alias="DependencyOperationName")
    """The name of the called operation in the dependency."""


class DependencyConfigDict(TypedDict):
    dependency_key_attributes: dict[str, str]
    dependency_operation_name: str
