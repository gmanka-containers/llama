import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from strata_cli.update_cmd import requested_hardware
from strata_control.shape_engine import ensure

FEED = "https://github.com/Niko1221/Strata/releases/latest/download"

for folder in ("engine", "shapes"):
    shutil.rmtree(ROOT / "components" / folder, ignore_errors=True)

exe = ensure("nemochonk", FEED, hardware=requested_hardware("hip-rx6000"))
assert exe
