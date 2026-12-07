import os
import sys

with open(os.path.join(os.path.dirname(__file__), "entry.txt"), "rb") as f:
    sys.stdout.buffer.write(f.read())
