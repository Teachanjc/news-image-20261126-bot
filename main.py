import os
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import draw


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    tmp = os.path.join(tempfile.gettempdir(), "news-image-20261126-entry.png")
    draw.render(tmp)
    dest = os.path.join(outdir, "entry.png")
    shutil.copyfile(tmp, dest)
    os.chmod(dest, 0o644)
    try:
        os.remove(tmp)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
