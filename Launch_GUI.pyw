# Launch beside manager.py using Python's windowed interpreter.
import os
import runpy
import sys
import traceback
from pathlib import Path
from tkinter import messagebox

base = Path(__file__).resolve().parent
os.chdir(base)
sys.path.insert(0, str(base))
try:
    runpy.run_path(str(base / "manager.py"), run_name="__main__")
except Exception:
    details = traceback.format_exc()
    try:
        (base / "Launch_Error.log").write_text(details, encoding="utf-8")
    except OSError:
        pass
    messagebox.showerror("CM launch error", details)
