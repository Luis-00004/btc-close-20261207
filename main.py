import os
import sys

with open(os.path.join(os.path.dirname(__file__), "entry.txt"), "r", encoding="utf-8") as f:
    sys.stdout.write(f.read())
