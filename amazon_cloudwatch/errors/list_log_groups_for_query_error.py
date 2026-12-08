from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListLogGroupsForQueryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListLogGroupsForQueryError:
    def map(self, status_code: int, content: bytes) -> ListLogGroupsForQueryErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_log_groups_for_query_error_mapper: Final[
    ErrorMapper[ListLogGroupsForQueryErrorBody]
] = _ListLogGroupsForQueryError()
