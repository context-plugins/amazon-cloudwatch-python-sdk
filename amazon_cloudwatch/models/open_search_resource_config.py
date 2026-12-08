from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OpenSearchResourceConfig(SdkBaseModel):
    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """To have the vended dashboard data encrypted with KMS instead of the CloudWatch Logs default encryption method,
    specify the ARN of the KMS key that you want to use."""

    data_source_role_arn: str = Field(alias="dataSourceRoleArn")
    """Specify the ARN of an IAM role that CloudWatch Logs will use to create the integration. This role must have the
    permissions necessary to access the OpenSearch Service collection to be able to create the dashboards. For more
    information about the permissions needed, see Permissions that the integration needs in the CloudWatch Logs User
    Guide."""

    dashboard_viewer_principals: list[str] = Field(alias="dashboardViewerPrincipals")
    """Specify the ARNs of IAM roles and IAM users who you want to grant permission to for viewing the dashboards. In
    addition to specifying these users here, you must also grant them the CloudWatchOpenSearchDashboardAccess IAM
    policy. For more information, see IAM policies for users."""

    application_arn: Optional[str] = Field(default=UNSET, alias="applicationArn")
    """If you want to use an existing OpenSearch Service application for your integration with OpenSearch Service,
    specify it here. If you omit this, a new application will be created."""

    retention_days: int = Field(alias="retentionDays")
    """Specify how many days that you want the data derived by OpenSearch Service to be retained in the index that the
    dashboard refers to. This also sets the maximum time period that you can choose when viewing data in the dashboard.
    Choosing a longer time frame will incur additional costs."""


class OpenSearchResourceConfigDict(TypedDict):
    kms_key_arn: NotRequired[str]
    data_source_role_arn: str
    dashboard_viewer_principals: list[str]
    application_arn: NotRequired[str]
    retention_days: int
