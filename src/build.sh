#!/bin/sh
# Render the profile images from HTML. Needs google-chrome and Pillow.
set -e
cd "$(dirname "$0")"
out=../profile/assets
shot() {
  google-chrome --headless --disable-gpu --hide-scrollbars --allow-file-access-from-files \
    --force-device-scale-factor="$5" --window-size="$3,$4" --screenshot="$PWD/$out/$2" \
    "file://$PWD/$1.html" 2>/dev/null
}
shot banner banner-wide.png 1584 520 1.5
shot banner banner-narrow.png 720 800 1.5
shot stack stack-wide.png 1584 820 1.5
shot stack stack-narrow.png 720 1230 1.5
python3 - "$out" <<'PY'
import sys, pathlib
from PIL import Image
for p in pathlib.Path(sys.argv[1]).glob("*.png"):
    im = Image.open(p).convert("RGB")
    if p.name.startswith("banner"):
        im.save(p.with_suffix(".jpg"), quality=92, subsampling=0, optimize=True)
        p.unlink()
    else:
        im.save(p, optimize=True)
PY
