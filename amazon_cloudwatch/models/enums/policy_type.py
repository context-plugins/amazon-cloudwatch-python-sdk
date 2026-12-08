from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolicyType(str, Enum):
    """The type of policy for this account policy."""

    DATA_PROTECTION_POLICY = "DATA_PROTECTION_POLICY"
    SUBSCRIPTION_FILTER_POLICY = "SUBSCRIPTION_FILTER_POLICY"
    FIELD_INDEX_POLICY = "FIELD_INDEX_POLICY"
    TRANSFORMER_POLICY = "TRANSFORMER_POLICY"
    METRIC_EXTRACTION_POLICY = "METRIC_EXTRACTION_POLICY"
    RETENTION_POLICY = "RETENTION_POLICY"

    __str__ = str.__str__


PolicyTypeOrStr: TypeAlias = Annotated[PolicyType | str, open_enum_validator(PolicyType)]
