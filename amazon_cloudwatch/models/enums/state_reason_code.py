from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateReasonCode(str, Enum):
    """If the canary creation or update failed, this field displays the reason code."""

    INVALID_PERMISSIONS = "INVALID_PERMISSIONS"
    CREATE_PENDING = "CREATE_PENDING"
    CREATE_IN_PROGRESS = "CREATE_IN_PROGRESS"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_PENDING = "UPDATE_PENDING"
    UPDATE_IN_PROGRESS = "UPDATE_IN_PROGRESS"
    UPDATE_COMPLETE = "UPDATE_COMPLETE"
    ROLLBACK_COMPLETE = "ROLLBACK_COMPLETE"
    ROLLBACK_FAILED = "ROLLBACK_FAILED"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"
    DELETE_FAILED = "DELETE_FAILED"
    SYNC_DELETE_IN_PROGRESS = "SYNC_DELETE_IN_PROGRESS"

    __str__ = str.__str__


StateReasonCodeOrStr: TypeAlias = Annotated[StateReasonCode | str, open_enum_validator(StateReasonCode)]
