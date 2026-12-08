from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3DeliveryConfiguration(SdkBaseModel):
    suffix_path: Optional[str] = Field(default=UNSET, alias="suffixPath")
    """This string allows re-configuring the S3 object prefix to contain either static or variable sections. The valid
    variables to use in the suffix path vary by log type. To find the values supported for the suffix path for each log
    type, use the DescribeConfigurationTemplates operation and check the allowedSuffixPathFields field in the response.
    For more information about how the destination prefix, suffix path, and Hive-compatible setting determine the Amazon
    S3 object key, see Amazon S3 object key for V2 deliveries."""

    enable_hive_compatible_path: Optional[bool] = Field(default=UNSET, alias="enableHiveCompatiblePath")
    """This parameter causes the S3 objects that contain delivered logs to use a prefix structure that allows for
    integration with Apache Hive."""


class S3DeliveryConfigurationDict(TypedDict):
    suffix_path: NotRequired[str]
    enable_hive_compatible_path: NotRequired[bool]
