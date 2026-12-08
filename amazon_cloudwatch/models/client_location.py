from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClientLocation(SdkBaseModel):
    as_name: str = Field(alias="ASName")
    """The name of the internet service provider (ISP) or network (ASN)."""

    as_number: int = Field(alias="ASNumber")
    """The Autonomous System Number (ASN) of the network at an impacted location."""

    country: str = Field(alias="Country")
    """The name of the country where the internet event is located."""

    subdivision: Optional[str] = Field(default=UNSET, alias="Subdivision")
    """The subdivision location where the health event is located. The subdivision usually maps to states in most
    countries (including the United States). For United Kingdom, it maps to a country (England, Scotland, Wales) or
    province (Northern Ireland)."""

    metro: Optional[str] = Field(default=UNSET, alias="Metro")
    """The metro area where the health event is located. Metro indicates a metropolitan region in the United States,
    such as the region around New York City. In non-US countries, this is a second-level subdivision. For example, in
    the United Kingdom, it could be a county, a London borough, a unitary authority, council area, and so on."""

    city: str = Field(alias="City")
    """The name of the city where the internet event is located."""

    latitude: float = Field(alias="Latitude")
    """The latitude where the internet event is located."""

    longitude: float = Field(alias="Longitude")
    """The longitude where the internet event is located."""


class ClientLocationDict(TypedDict):
    as_name: str
    as_number: int
    country: str
    subdivision: NotRequired[str]
    metro: NotRequired[str]
    city: str
    latitude: float
    longitude: float
