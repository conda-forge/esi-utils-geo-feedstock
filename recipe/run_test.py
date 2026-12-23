"""Check installed geographic modules and their bundled data."""

from importlib.metadata import version
from importlib.resources import files
import json
import os

from esi_utils_geo.city import Cities
from esi_utils_geo.compass import get_compass_dir_azimuth

assert version("esi-utils-geo") == os.environ["PKG_VERSION"]
assert get_compass_dir_azimuth(90) == "E"
data = files("esi_utils_geo.data")
fonts = json.loads(data.joinpath("postscript_fonts.json").read_text())
assert "Helvetica" in fonts
assert len(Cities.fromDefault()) > 0
