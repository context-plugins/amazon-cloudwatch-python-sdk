from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScopePutAccountPolicyRequest(str, Enum):
    """Currently the only valid value for this parameter is ALL, which specifies that the data protection policy applies
    to all log groups in the account. If you omit this parameter, the default of ALL is used."""

    ALL = "ALL"

    __str__ = str.__str__


ScopePutAccountPolicyRequestOrStr: TypeAlias = Annotated[
    ScopePutAccountPolicyRequest | str, open_enum_validator(ScopePutAccountPolicyRequest)
]
