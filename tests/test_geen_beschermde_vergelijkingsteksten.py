"""De openbare hoofdstukdata bevat geen beschermde vergelijkingsteksten meer."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERBODEN = ('"hsv"', '"nbg51"')


def test_data_bevat_geen_hsv_of_nbg51():
    treffers = []
    for pad in (ROOT / "data").rglob("*"):
        if not pad.is_file() or pad.suffix in (".mp3", ".png", ".jpg", ".webp"):
            continue
        try:
            tekst = pad.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        if any(sleutel in tekst for sleutel in VERBODEN):
            treffers.append(str(pad.relative_to(ROOT)))
    assert not treffers, treffers[:10]
