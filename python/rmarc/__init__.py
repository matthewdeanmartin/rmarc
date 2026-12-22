# ruff: noqa

from importlib.metadata import PackageNotFoundError as _PackageNotFoundError
from importlib.metadata import version as _version

# The installed package's own metadata, so it always matches the release. The Rust
# crate's version in Cargo.toml is separate and is not bumped by releases.
try:
    __version__ = _version("rmarc")
except _PackageNotFoundError:
    __version__ = "0+unknown"


def version() -> str:
    """Return the installed rmarc version."""
    return __version__


from rmarc.constants import *
from rmarc.exceptions import *
from rmarc.field import *
from rmarc.leader import *
from rmarc.marc8 import MARC8ToUnicode, marc8_to_unicode
from rmarc.marcjson import *
from rmarc.marcxml import *
from rmarc.reader import *
from rmarc.record import *
from rmarc.writer import *
