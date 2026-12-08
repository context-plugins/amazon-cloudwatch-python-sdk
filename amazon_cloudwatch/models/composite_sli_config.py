from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .composite_sli_component import CompositeSliComponent, CompositeSliComponentDict
from .selection_config import SelectionConfig, SelectionConfigDict


class CompositeSliConfig(SdkBaseModel):
    selection_config: SelectionConfig = Field(alias="SelectionConfig")
    components: Optional[list[CompositeSliComponent]] = Field(default=UNSET, alias="Components")
    """The list of operations included in this composite SLI. You must specify between 2 and 20 components. Each
    component is a CompositeSliComponent that identifies a single operation by its OperationName."""


class CompositeSliConfigDict(TypedDict):
    selection_config: SelectionConfigDict
    components: NotRequired[list[CompositeSliComponentDict]]
