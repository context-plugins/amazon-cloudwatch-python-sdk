from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeConfigurationTemplates(str, Enum):
    LOGS_20140328_DESCRIBE_CONFIGURATION_TEMPLATES = "Logs_20140328.DescribeConfigurationTemplates"

    __str__ = str.__str__


XAmzTargetDescribeConfigurationTemplatesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeConfigurationTemplates | str, open_enum_validator(XAmzTargetDescribeConfigurationTemplates)
]
