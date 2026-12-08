from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.invalid_policy_revision_id_exception import InvalidPolicyRevisionIdException
from ..models.policy_not_found_exception import PolicyNotFoundException
from ..models.rum_access_denied_exception import RumAccessDeniedException
from ..models.rum_conflict_exception import RumConflictException
from ..models.rum_internal_server_exception import RumInternalServerException
from ..models.throttling_exception import ThrottlingException

DeleteResourcePolicyErrorBody: TypeAlias = (
    InvalidPolicyRevisionIdException
    | RumAccessDeniedException
    | PolicyNotFoundException
    | RumConflictException
    | ThrottlingException
    | RumInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _DeleteResourcePolicyError:
    def map(self, status_code: int, content: bytes) -> DeleteResourcePolicyErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidPolicyRevisionIdException](content)
            case 403:
                return decode_json[RumAccessDeniedException](content)
            case 404:
                return decode_json[PolicyNotFoundException](content)
            case 409:
                return decode_json[RumConflictException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[RumInternalServerException](content)
            case _:
                return RawError(status_code, content)


delete_resource_policy_error_mapper: Final[ErrorMapper[DeleteResourcePolicyErrorBody]] = _DeleteResourcePolicyError()
