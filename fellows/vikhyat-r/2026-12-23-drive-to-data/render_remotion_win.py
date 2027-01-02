"""Current-module Windows adapter; validation and provenance remain upstream."""
import runpy,sys
from pathlib import Path
w=Path(__file__).resolve().parents[2]
assert (w/'render_registered.py').is_file()
sys.path.insert(0,str(w))
runpy.run_path(str(w/'render_registered.py'),run_name='__main__')