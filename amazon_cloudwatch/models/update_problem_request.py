from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.update_status import UpdateStatusOrStr
from .enums.visibility_update_problem_request import VisibilityUpdateProblemRequestOrStr


class UpdateProblemRequest(SdkBaseModel):
    problem_id: str = Field(alias="ProblemId")
    """The ID of the problem."""

    update_status: Optional[UpdateStatusOrStr] = Field(default=UNSET, alias="UpdateStatus")
    """The status of the problem. Arguments can be passed for only problems that show a status of RECOVERING."""

    visibility: Optional[VisibilityUpdateProblemRequestOrStr] = Field(default=UNSET, alias="Visibility")
    """The visibility of a problem. When you pass a value of IGNORED, the problem is removed from the default view, and
    all notifications for the problem are suspended. When VISIBLE is passed, the IGNORED action is reversed."""


class UpdateProblemRequestDict(TypedDict):
    problem_id: str
    update_status: NotRequired[UpdateStatusOrStr]
    visibility: NotRequired[VisibilityUpdateProblemRequestOrStr]
