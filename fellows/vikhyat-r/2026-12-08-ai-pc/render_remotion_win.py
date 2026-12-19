"""Reel-local entry point for the isolated registered Composer renderer."""
import sys
from pathlib import Path
root=Path(__file__).resolve().parents[2]
assert (root/'render_isolated.py').is_file()
sys.path.insert(0,str(root))
from render_isolated import render
render(sys.argv[1])
