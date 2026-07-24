import sys
from pathlib import Path

# Ensure `src/` is on sys.path for imports during tests
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from allyhorigx.app import greet


def test_greet():
    assert greet("Alice") == "Hello, Alice!"
