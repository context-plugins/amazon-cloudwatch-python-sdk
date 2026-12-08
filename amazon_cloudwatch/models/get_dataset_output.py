from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetDatasetOutput(SdkBaseModel):
    dataset_id: str = Field(alias="DatasetId")
    """Returns the identifier of the dataset."""

    arn: str = Field(alias="Arn")
    """Returns the Amazon Resource Name (ARN) of the dataset, in the format
    arn:aws:cloudwatch:Region:account-id:dataset/dataset-id ."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """Returns the Amazon Resource Name (ARN) of the customer managed Amazon Web Services KMS key that is currently
    associated with the dataset, if any. If the dataset is not associated with a customer managed KMS key, this field is
    not included in the response and the dataset is encrypted at rest using an Amazon Web Services owned key."""


class GetDatasetOutputDict(TypedDict):
    dataset_id: str
    arn: str
    kms_key_arn: NotRequired[str]
