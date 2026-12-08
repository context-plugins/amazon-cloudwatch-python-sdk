from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LogGroupConfiguration(SdkBaseModel):
    filter: str = Field(alias="Filter")
    """Use this field to specify which log groups are to share their log events with the monitoring account. Use the
    term LogGroupName and one or more of the following operands. Use single quotation marks (') around log group names.
    The matching of log group names is case sensitive. Each filter has a limit of five conditional operands. Conditional
    operands are AND and OR. = and != AND OR LIKE and NOT LIKE. These can be used only as prefix searches. Include a %
    at the end of the string that you want to search for and include. IN and NOT IN, using parentheses ( ) Examples:
    LogGroupName IN ('This-Log-Gr"""


class LogGroupConfigurationDict(TypedDict):
    filter: str
