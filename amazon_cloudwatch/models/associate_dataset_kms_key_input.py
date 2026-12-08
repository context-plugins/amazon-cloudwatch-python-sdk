from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssociateDatasetKmsKeyInput(SdkBaseModel):
    dataset_identifier: str = Field(alias="DatasetIdentifier")
    """Specifies the identifier of the dataset that you want to associate the KMS key with. For the default dataset, you
    can specify either default or the full dataset Amazon Resource Name (ARN) in the format
    arn:aws:cloudwatch:Region:account-id:dataset/default."""

    kms_key_arn: str = Field(alias="KmsKeyArn")
    """Specifies the Amazon Resource Name (ARN) of the customer managed KMS key to associate with the dataset. The key
    must be a symmetric encryption KMS key (SYMMETRIC_DEFAULT) in the same Amazon Web Services Region as the dataset.
    The ARN must be in the format arn:aws:kms:Region:account-id:key/key-id . Key IDs, aliases, and alias ARNs are not
    accepted. For more information about KMS key ARNs, see Key ARN in the Amazon Web Services Key Management Service
    Developer Guide."""


class AssociateDatasetKmsKeyInputDict(TypedDict):
    dataset_identifier: str
    kms_key_arn: str
