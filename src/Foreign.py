# pypurs: raw
import sys

_UNDEFINED = sys.modules.setdefault("_pypurs_foreign_undef", object())


def typeOf(value):
    if value is _UNDEFINED:
        return "undefined"
    if value is None:
        return "object"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, (int, float)):
        return "number"
    if isinstance(value, str):
        return "string"
    if callable(value):
        return "function"
    return "object"


def tagOf(value):
    if value is _UNDEFINED:
        return "Undefined"
    if value is None:
        return "Null"
    if isinstance(value, bool):
        return "Boolean"
    if isinstance(value, (int, float)):
        return "Number"
    if isinstance(value, str):
        return "String"
    if isinstance(value, list):
        return "Array"
    ps_tag = getattr(value, "_ps_tag", None)
    if ps_tag is not None:
        return ps_tag
    if callable(value):
        return "Function"
    return "Object"


def isNull(value):
    return value is None


def isUndefined(value):
    return value is _UNDEFINED


def isArray(value):
    return isinstance(value, list)
