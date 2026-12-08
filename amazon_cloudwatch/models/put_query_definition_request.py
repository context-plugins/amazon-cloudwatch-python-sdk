from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.query_language_put_query_definition_request import QueryLanguagePutQueryDefinitionRequestOrStr
from .query_parameter import QueryParameter, QueryParameterDict


class PutQueryDefinitionRequest(SdkBaseModel):
    query_language: Optional[QueryLanguagePutQueryDefinitionRequestOrStr] = Field(default=UNSET, alias="queryLanguage")
    """Specify the query language to use for this query. The options are Logs Insights QL, OpenSearch PPL, and
    OpenSearch SQL. For more information about the query languages that CloudWatch Logs supports, see Supported query
    languages."""

    name: str
    """A name for the query definition. If you are saving numerous query definitions, we recommend that you name them.
    This way, you can find the ones you want by using the first part of the name as a filter in the
    queryDefinitionNamePrefix parameter of DescribeQueryDefinitions."""

    query_definition_id: Optional[str] = Field(default=UNSET, alias="queryDefinitionId")
    """If you are updating a query definition, use this parameter to specify the ID of the query definition that you
    want to update. You can use DescribeQueryDefinitions to retrieve the IDs of your saved query definitions. If you are
    creating a query definition, do not specify this parameter. CloudWatch generates a unique ID for the new query
    definition and include it in the response to this operation."""

    log_group_names: Optional[list[str]] = Field(default=UNSET, alias="logGroupNames")
    """Use this parameter to include specific log groups as part of your query definition. If your query uses the
    OpenSearch Service query language, you specify the log group names inside the querystring instead of here. If you
    are updating an existing query definition for the Logs Insights QL or OpenSearch Service PPL and you omit this
    parameter, then the updated definition will contain no log groups."""

    query_string: str = Field(alias="queryString")
    """The query string to use for this definition. For more information, see CloudWatch Logs Insights Query Syntax."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Used as an idempotency token, to avoid returning an exception if the service receives the same request twice
    because of a network error."""

    parameters: Optional[list[QueryParameter]] = UNSET
    """Use this parameter to include specific query parameters as part of your query definition. Query parameters are
    supported only for Logs Insights QL queries. Query parameters allow you to use placeholder variables in your query
    string that are substituted with values at execution time. Use the {{parameterName}} syntax in your query string to
    reference a parameter."""


class PutQueryDefinitionRequestDict(TypedDict):
    query_language: NotRequired[QueryLanguagePutQueryDefinitionRequestOrStr]
    name: str
    query_definition_id: NotRequired[str]
    log_group_names: NotRequired[list[str]]
    query_string: str
    client_token: NotRequired[str]
    parameters: NotRequired[list[QueryParameterDict]]
