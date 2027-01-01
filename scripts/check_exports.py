"""Check exports after running plots.py and docs/overview.py."""
from pathlib import Path
from xml.etree import ElementTree
from PIL import Image

root = Path(__file__).resolve().parents[1]
out = root / "Figures"


def dimensions(path):
    with Image.open(path) as image:
        image.load()
        return image.size


for n in range(3, 9):
    stem = f"Figure_{n}"
    png = out / (stem + ".png")
    size = dimensions(png)
    if size != dimensions(root / "gallery" / png.name) or size[0] != 6300:
        raise ValueError(f"Unexpected PNG dimensions for {stem}")
    dimensions(out / f"check{n}.png")
    pdf = (out / (stem + ".pdf")).read_bytes()
    if not (pdf.startswith(b"%PDF-") and pdf.rstrip().endswith(b"%%EOF")):
        raise ValueError(f"Incomplete PDF for {stem}")
    if not ElementTree.parse(out / (stem + ".svg")).getroot().tag.endswith("}svg"):
        raise ValueError(f"Invalid SVG for {stem}")
    print(stem, size)
if dimensions(root / "docs/overview.png") not in {(2000, 869), (2000, 870)}:
    raise ValueError("Unexpected overview dimensions")
