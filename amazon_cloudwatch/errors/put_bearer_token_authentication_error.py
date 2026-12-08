from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutBearerTokenAuthenticationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutBearerTokenAuthenticationError:
    def map(self, status_code: int, content: bytes) -> PutBearerTokenAuthenticationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_bearer_token_authentication_error_mapper: Final[
    ErrorMapper[PutBearerTokenAuthenticationErrorBody]
] = _PutBearerTokenAuthenticationError()
