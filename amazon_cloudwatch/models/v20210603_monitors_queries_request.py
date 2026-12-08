from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_parameter import FilterParameter, FilterParameterDict


class V20210603MonitorsQueriesRequest(SdkBaseModel):
    start_time: str = Field(alias="StartTime")
    """The timestamp that is the beginning of the period that you want to retrieve data for with your query."""

    end_time: str = Field(alias="EndTime")
    """The timestamp that is the end of the period that you want to retrieve data for with your query."""

    query_type: str = Field(alias="QueryType")
    """The type of query to run. The following are the three types of queries that you can run using the Internet
    Monitor query interface: MEASUREMENTS: Provides availability score, performance score, total traffic, and round-trip
    times, at 5 minute intervals. TOP_LOCATIONS: Provides availability score, performance score, total traffic, and time
    to first byte (TTFB) information, for the top location and ASN combinations that you're monitoring, by traffic
    volume. TOP_LOCATION_DETAILS: Provides TTFB for Amazon CloudFront, your current configuration, and the best
    performing EC2 configuration, at 1 hour"""

    filter_parameters: Optional[list[FilterParameter]] = Field(default=UNSET, alias="FilterParameters")
    """The FilterParameters field that you use with Amazon CloudWatch Internet Monitor queries is a string the defines
    how you want a query to be filtered. The filter parameters that you can specify depend on the query type, since each
    query type returns a different set of Internet Monitor data. For more information about specifying filter
    parameters, see Using the Amazon CloudWatch Internet Monitor query interface in the Amazon CloudWatch Internet
    Monitor User Guide."""

    linked_account_id: Optional[str] = Field(default=UNSET, alias="LinkedAccountId")
    """The account ID for an account that you've set up cross-account sharing for in Amazon CloudWatch Internet Monitor.
    You configure cross-account sharing by using Amazon CloudWatch Observability Access Manager. For more information,
    see Internet Monitor cross-account observability in the Amazon CloudWatch Internet Monitor User Guide."""


class V20210603MonitorsQueriesRequestDict(TypedDict):
    start_time: str
    end_time: str
    query_type: str
    filter_parameters: NotRequired[list[FilterParameterDict]]
    linked_account_id: NotRequired[str]
