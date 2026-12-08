from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchAmazonCloudwatchApiApi(str, Enum):
    GRANITE_SERVICE_VERSION20100801_ASSOCIATE_DATASET_KMS_KEY = "GraniteServiceVersion20100801.AssociateDatasetKmsKey"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchAmazonCloudwatchApiApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchAmazonCloudwatchApiApi | str,
    open_enum_validator(XAmzTargetAmazonCloudWatchAmazonCloudwatchApiApi),
]
