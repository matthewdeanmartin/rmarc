"""Optional fast-library detection for XML acceleration, and shared JSON helpers."""

import json as _json

__all__ = ["HAS_LXML", "json_loads", "json_dumps"]


def json_loads(data):
    # MARC control characters are technically invalid in JSON but occur in practice.
    return _json.loads(data, strict=False)


def json_dumps(obj) -> str:
    return _json.dumps(obj)


lxml_ET = None
try:
    import lxml.etree as _lxml_ET

    HAS_LXML = True
    lxml_ET = _lxml_ET
except ImportError:
    HAS_LXML = False
    lxml_ET = None
