from pathlib import Path

ASSETS_PATH = Path(__file__).parent / "assets"

# Use an explicit check rather than `assert`, which is stripped under `python -O`
# and raises an uninformative AssertionError otherwise.
if not ASSETS_PATH.is_dir():
    raise RuntimeError(f"Assets directory missing: {ASSETS_PATH}")
