from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutBearerTokenAuthentication(str, Enum):
    LOGS_20140328_PUT_BEARER_TOKEN_AUTHENTICATION = "Logs_20140328.PutBearerTokenAuthentication"

    __str__ = str.__str__


XAmzTargetPutBearerTokenAuthenticationOrStr: TypeAlias = Annotated[
    XAmzTargetPutBearerTokenAuthentication | str, open_enum_validator(XAmzTargetPutBearerTokenAuthentication)
]
