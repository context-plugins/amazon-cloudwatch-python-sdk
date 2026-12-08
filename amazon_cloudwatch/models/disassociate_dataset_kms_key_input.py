from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisassociateDatasetKmsKeyInput(SdkBaseModel):
    dataset_identifier: str = Field(alias="DatasetIdentifier")
    """Specifies the identifier of the dataset from which to remove the KMS key association. For the default dataset,
    you can specify either default or the full dataset Amazon Resource Name (ARN) in the format
    arn:aws:cloudwatch:Region:account-id:dataset/default."""


class DisassociateDatasetKmsKeyInputDict(TypedDict):
    dataset_identifier: str
