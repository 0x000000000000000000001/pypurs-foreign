# pypurs: raw
import sys

_UNDEFINED = sys.modules.setdefault("_pypurs_foreign_undef", object())


def unsafeReadPropImpl(f, s, key, value):
    if value is None or value is _UNDEFINED:
        return f
    if isinstance(value, dict):
        return s(value.get(key, _UNDEFINED))
    if isinstance(value, list) and isinstance(key, int):
        if 0 <= key < len(value):
            return s(value[key])
        return s(_UNDEFINED)
    if isinstance(value, list) and key == "length":
        return s(len(value))
    return s(_UNDEFINED)


def unsafeHasOwnProperty(prop, value):
    if isinstance(value, dict):
        return prop in value
    if isinstance(value, list) and isinstance(prop, int):
        return 0 <= prop < len(value)
    return False


def unsafeHasProperty(prop, value):
    return unsafeHasOwnProperty(prop, value)
