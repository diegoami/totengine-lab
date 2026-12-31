"""Follow-up to hold.py. Use the same checkout and PYTHONPATH."""
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
from hold import play


if __name__ == "__main__":
    Path("hold").mkdir(exist_ok=True)
    with ProcessPoolExecutor(3) as pool:
        rows = list(pool.map(play, [(s, "finance") for s in range(31601, 31625)]))
    Path("finance.json").write_text(json.dumps(rows, indent=1)+"\n")
