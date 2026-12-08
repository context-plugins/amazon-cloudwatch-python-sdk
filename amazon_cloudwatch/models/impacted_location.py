from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .internet_health import InternetHealth, InternetHealthDict
from .network_impairment import NetworkImpairment, NetworkImpairmentDict


class ImpactedLocation(SdkBaseModel):
    as_name: str = Field(alias="ASName")
    """The name of the internet service provider (ISP) or network (ASN)."""

    as_number: int = Field(alias="ASNumber")
    """The Autonomous System Number (ASN) of the network at an impacted location."""

    country: str = Field(alias="Country")
    """The name of the country where the health event is located."""

    subdivision: Optional[str] = Field(default=UNSET, alias="Subdivision")
    """The subdivision location where the health event is located. The subdivision usually maps to states in most
    countries (including the United States). For United Kingdom, it maps to a country (England, Scotland, Wales) or
    province (Northern Ireland)."""

    metro: Optional[str] = Field(default=UNSET, alias="Metro")
    """The metro area where the health event is located. Metro indicates a metropolitan region in the United States,
    such as the region around New York City. In non-US countries, this is a second-level subdivision. For example, in
    the United Kingdom, it could be a county, a London borough, a unitary authority, council area, and so on."""

    city: Optional[str] = Field(default=UNSET, alias="City")
    """The name of the city where the health event is located."""

    latitude: Optional[float] = Field(default=UNSET, alias="Latitude")
    """The latitude where the health event is located."""

    longitude: Optional[float] = Field(default=UNSET, alias="Longitude")
    """The longitude where the health event is located."""

    country_code: Optional[str] = Field(default=UNSET, alias="CountryCode")
    """The country code where the health event is located. The ISO 3166-2 codes for the country is provided, when
    available."""

    subdivision_code: Optional[str] = Field(default=UNSET, alias="SubdivisionCode")
    """The subdivision code where the health event is located. The ISO 3166-2 codes for country subdivisions is
    provided, when available."""

    service_location: Optional[str] = Field(default=UNSET, alias="ServiceLocation")
    """The service location where the health event is located."""

    status: str = Field(alias="Status")
    """The status of the health event at an impacted location."""

    caused_by: Optional[NetworkImpairment] = Field(default=UNSET, alias="CausedBy")
    internet_health: Optional[InternetHealth] = Field(default=UNSET, alias="InternetHealth")
    ipv4_prefixes: Optional[list[str]] = Field(default=UNSET, alias="Ipv4Prefixes")
    """The IPv4 prefixes at the client location that was impacted by the health event."""


class ImpactedLocationDict(TypedDict):
    as_name: str
    as_number: int
    country: str
    subdivision: NotRequired[str]
    metro: NotRequired[str]
    city: NotRequired[str]
    latitude: NotRequired[float]
    longitude: NotRequired[float]
    country_code: NotRequired[str]
    subdivision_code: NotRequired[str]
    service_location: NotRequired[str]
    status: str
    caused_by: NotRequired[NetworkImpairmentDict]
    internet_health: NotRequired[InternetHealthDict]
    ipv4_prefixes: NotRequired[list[str]]
