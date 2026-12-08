from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .add_keys import AddKeys, AddKeysDict
from .copy_value import CopyValue, CopyValueDict
from .csv import Csv, CsvDict
from .date_time_converter_model import DateTimeConverterModel, DateTimeConverterModelDict
from .delete_keys import DeleteKeys, DeleteKeysDict
from .grok import Grok, GrokDict
from .list_to_map import ListToMap, ListToMapDict
from .lower_case_string import LowerCaseString, LowerCaseStringDict
from .move_keys import MoveKeys, MoveKeysDict
from .parse_cloudfront import ParseCloudfront, ParseCloudfrontDict
from .parse_json import ParseJson, ParseJsonDict
from .parse_key_value import ParseKeyValue, ParseKeyValueDict
from .parse_postgres import ParsePostgres, ParsePostgresDict
from .parse_route53 import ParseRoute53, ParseRoute53Dict
from .parse_to_ocsf import ParseToOcsf, ParseToOcsfDict
from .parse_vpc import ParseVpc, ParseVpcDict
from .parse_waf import ParseWaf, ParseWafDict
from .rename_keys import RenameKeys, RenameKeysDict
from .split_string import SplitString, SplitStringDict
from .substitute_string import SubstituteString, SubstituteStringDict
from .trim_string import TrimString, TrimStringDict
from .type_converter import TypeConverter, TypeConverterDict
from .upper_case_string import UpperCaseString, UpperCaseStringDict


class Processor(SdkBaseModel):
    add_keys: Optional[AddKeys] = Field(default=UNSET, alias="addKeys")
    copy_value: Optional[CopyValue] = Field(default=UNSET, alias="copyValue")
    csv: Optional[Csv] = UNSET
    date_time_converter: Optional[DateTimeConverterModel] = Field(default=UNSET, alias="dateTimeConverter")
    delete_keys: Optional[DeleteKeys] = Field(default=UNSET, alias="deleteKeys")
    grok: Optional[Grok] = UNSET
    list_to_map: Optional[ListToMap] = Field(default=UNSET, alias="listToMap")
    lower_case_string: Optional[LowerCaseString] = Field(default=UNSET, alias="lowerCaseString")
    move_keys: Optional[MoveKeys] = Field(default=UNSET, alias="moveKeys")
    parse_cloudfront: Optional[ParseCloudfront] = Field(default=UNSET, alias="parseCloudfront")
    parse_json: Optional[ParseJson] = Field(default=UNSET, alias="parseJSON")
    parse_key_value: Optional[ParseKeyValue] = Field(default=UNSET, alias="parseKeyValue")
    parse_route53: Optional[ParseRoute53] = Field(default=UNSET, alias="parseRoute53")
    parse_to_ocsf: Optional[ParseToOcsf] = Field(default=UNSET, alias="parseToOCSF")
    parse_postgres: Optional[ParsePostgres] = Field(default=UNSET, alias="parsePostgres")
    parse_vpc: Optional[ParseVpc] = Field(default=UNSET, alias="parseVPC")
    parse_waf: Optional[ParseWaf] = Field(default=UNSET, alias="parseWAF")
    rename_keys: Optional[RenameKeys] = Field(default=UNSET, alias="renameKeys")
    split_string: Optional[SplitString] = Field(default=UNSET, alias="splitString")
    substitute_string: Optional[SubstituteString] = Field(default=UNSET, alias="substituteString")
    trim_string: Optional[TrimString] = Field(default=UNSET, alias="trimString")
    type_converter: Optional[TypeConverter] = Field(default=UNSET, alias="typeConverter")
    upper_case_string: Optional[UpperCaseString] = Field(default=UNSET, alias="upperCaseString")


class ProcessorDict(TypedDict):
    add_keys: NotRequired[AddKeysDict]
    copy_value: NotRequired[CopyValueDict]
    csv: NotRequired[CsvDict]
    date_time_converter: NotRequired[DateTimeConverterModelDict]
    delete_keys: NotRequired[DeleteKeysDict]
    grok: NotRequired[GrokDict]
    list_to_map: NotRequired[ListToMapDict]
    lower_case_string: NotRequired[LowerCaseStringDict]
    move_keys: NotRequired[MoveKeysDict]
    parse_cloudfront: NotRequired[ParseCloudfrontDict]
    parse_json: NotRequired[ParseJsonDict]
    parse_key_value: NotRequired[ParseKeyValueDict]
    parse_route53: NotRequired[ParseRoute53Dict]
    parse_to_ocsf: NotRequired[ParseToOcsfDict]
    parse_postgres: NotRequired[ParsePostgresDict]
    parse_vpc: NotRequired[ParseVpcDict]
    parse_waf: NotRequired[ParseWafDict]
    rename_keys: NotRequired[RenameKeysDict]
    split_string: NotRequired[SplitStringDict]
    substitute_string: NotRequired[SubstituteStringDict]
    trim_string: NotRequired[TrimStringDict]
    type_converter: NotRequired[TypeConverterDict]
    upper_case_string: NotRequired[UpperCaseStringDict]
