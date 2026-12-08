from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolicyTypeDescribeAccountPoliciesRequest(str, Enum):
    """Use this parameter to limit the returned policies to only the policies that match the policy type that you
    specify."""

    DATA_PROTECTION_POLICY = "DATA_PROTECTION_POLICY"
    SUBSCRIPTION_FILTER_POLICY = "SUBSCRIPTION_FILTER_POLICY"
    FIELD_INDEX_POLICY = "FIELD_INDEX_POLICY"
    TRANSFORMER_POLICY = "TRANSFORMER_POLICY"
    METRIC_EXTRACTION_POLICY = "METRIC_EXTRACTION_POLICY"
    RETENTION_POLICY = "RETENTION_POLICY"

    __str__ = str.__str__


PolicyTypeDescribeAccountPoliciesRequestOrStr: TypeAlias = Annotated[
    PolicyTypeDescribeAccountPoliciesRequest | str, open_enum_validator(PolicyTypeDescribeAccountPoliciesRequest)
]
