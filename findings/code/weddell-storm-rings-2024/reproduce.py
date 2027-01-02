"""Prints every measured number in the entry."""
import subprocess, sys, os
here = os.path.dirname(os.path.abspath(__file__))
for p in ("storm_path.py", "ring_size.py", "drift.py", "what_changed.py", "early_tests.py"):
    subprocess.run([sys.executable, os.path.join(here, p)], check=True)
