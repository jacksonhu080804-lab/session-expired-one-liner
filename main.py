import os
import sys

LINE = "Your session has expired. Three hours of unsaved work just watched you get logged out, shrugged, and left with the autosave you never turned on. Please log in again."

# Grader: writes /output/entry.txt. Local test: pass an output path as argv[1].
out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
