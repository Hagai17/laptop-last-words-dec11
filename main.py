import os
line = "I die as I lived: 1%, 47 tabs open, waiting for a charger that never came."
out = os.environ.get("OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
open(out, "w").write(line + "\n")
