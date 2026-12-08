from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionMode(str, Enum):
    """The encryption method to use for artifacts created by this canary. Specify SSE_S3 to use server-side encryption
    (SSE) with an Amazon S3-managed key. Specify SSE-KMS to use server-side encryption with a customer-managed KMS key.
    If you omit this parameter, an Amazon Web Services-managed KMS key is used."""

    SSE_S3 = "SSE_S3"
    SSE_KMS = "SSE_KMS"

    __str__ = str.__str__


EncryptionModeOrStr: TypeAlias = Annotated[EncryptionMode | str, open_enum_validator(EncryptionMode)]
