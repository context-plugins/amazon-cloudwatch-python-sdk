from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .open_search_application import OpenSearchApplication, OpenSearchApplicationDict
from .open_search_collection import OpenSearchCollection, OpenSearchCollectionDict
from .open_search_data_access_policy import OpenSearchDataAccessPolicy, OpenSearchDataAccessPolicyDict
from .open_search_data_source import OpenSearchDataSource, OpenSearchDataSourceDict
from .open_search_encryption_policy import OpenSearchEncryptionPolicy, OpenSearchEncryptionPolicyDict
from .open_search_lifecycle_policy import OpenSearchLifecyclePolicy, OpenSearchLifecyclePolicyDict
from .open_search_network_policy import OpenSearchNetworkPolicy, OpenSearchNetworkPolicyDict
from .open_search_workspace import OpenSearchWorkspace, OpenSearchWorkspaceDict


class OpenSearchIntegrationDetails(SdkBaseModel):
    data_source: Optional[OpenSearchDataSource] = Field(default=UNSET, alias="dataSource")
    application: Optional[OpenSearchApplication] = UNSET
    collection: Optional[OpenSearchCollection] = UNSET
    workspace: Optional[OpenSearchWorkspace] = UNSET
    encryption_policy: Optional[OpenSearchEncryptionPolicy] = Field(default=UNSET, alias="encryptionPolicy")
    network_policy: Optional[OpenSearchNetworkPolicy] = Field(default=UNSET, alias="networkPolicy")
    access_policy: Optional[OpenSearchDataAccessPolicy] = Field(default=UNSET, alias="accessPolicy")
    lifecycle_policy: Optional[OpenSearchLifecyclePolicy] = Field(default=UNSET, alias="lifecyclePolicy")


class OpenSearchIntegrationDetailsDict(TypedDict):
    data_source: NotRequired[OpenSearchDataSourceDict]
    application: NotRequired[OpenSearchApplicationDict]
    collection: NotRequired[OpenSearchCollectionDict]
    workspace: NotRequired[OpenSearchWorkspaceDict]
    encryption_policy: NotRequired[OpenSearchEncryptionPolicyDict]
    network_policy: NotRequired[OpenSearchNetworkPolicyDict]
    access_policy: NotRequired[OpenSearchDataAccessPolicyDict]
    lifecycle_policy: NotRequired[OpenSearchLifecyclePolicyDict]
