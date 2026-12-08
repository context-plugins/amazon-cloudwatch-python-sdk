from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.language import LanguageOrStr


class CodeLocation(SdkBaseModel):
    language: LanguageOrStr = Field(alias="Language")
    """The programming language for this instrumentation point, such as Java, Python, or JavaScript."""

    code_unit: Optional[str] = Field(default=UNSET, alias="CodeUnit")
    """The package, module, or namespace that contains the target code, for example com.amazon.payment or
    payment_service."""

    class_name: Optional[str] = Field(default=UNSET, alias="ClassName")
    """The class or type name that contains the method. This is required for Java and optional for Python module-level
    functions."""

    method_name: Optional[str] = Field(default=UNSET, alias="MethodName")
    """The method or function name to instrument, such as validateCreditCard or __init__."""

    file_path: str = Field(alias="FilePath")
    """The source file path relative to the project or source root, such as src/payment/PaymentProcessor.java or
    src/payment/PaymentProcessor.py."""

    line_number: Optional[int] = Field(default=UNSET, alias="LineNumber")
    """The line number to instrument. Provide this to disambiguate overloaded methods and to target a specific line when
    needed."""


class CodeLocationDict(TypedDict):
    language: LanguageOrStr
    code_unit: NotRequired[str]
    class_name: NotRequired[str]
    method_name: NotRequired[str]
    file_path: str
    line_number: NotRequired[int]
