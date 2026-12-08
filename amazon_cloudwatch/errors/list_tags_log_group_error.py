from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTagsLogGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTagsLogGroupError:
    def map(self, status_code: int, content: bytes) -> ListTagsLogGroupErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_tags_log_group_error_mapper: Final[ErrorMapper[ListTagsLogGroupErrorBody]] = _ListTagsLogGroupError()
