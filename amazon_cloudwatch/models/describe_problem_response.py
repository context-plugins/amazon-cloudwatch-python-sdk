from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .problem import Problem, ProblemDict


class DescribeProblemResponse(SdkBaseModel):
    problem: Optional[Problem] = Field(default=UNSET, alias="Problem")
    sns_notification_arn: Optional[str] = Field(default=UNSET, alias="SNSNotificationArn")
    """The SNS notification topic ARN of the problem."""


class DescribeProblemResponseDict(TypedDict):
    problem: NotRequired[ProblemDict]
    sns_notification_arn: NotRequired[str]
