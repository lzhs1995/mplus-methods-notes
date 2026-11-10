#!/usr/bin/env python3
"""Check synthetic data and repository links; does not run or validate Mplus."""
import hashlib
import json
import math
from pathlib import Path
import re
import tempfile
from urllib.parse import unquote

from generate_synthetic import generate

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_COLUMNS = {"mediation": 3, "moderation": 3, "lta": 8,
                    "mover-stayer": 12, "multiple-group": 9}


def main():
    with tempfile.TemporaryDirectory(prefix="mplus-synthetic-a-") as first, \
            tempfile.TemporaryDirectory(prefix="mplus-synthetic-b-") as second:
        a, b = generate(first), generate(second)
        assert a == b, "fixed-seed generation differs"
        for topic, columns in EXPECTED_COLUMNS.items():
            path = Path(first) / topic / "synthetic.dat"
            rows = [list(map(float, line.split())) for line in path.read_text().splitlines()]
            assert len(rows) == 1200, topic
            assert all(len(row) == columns for row in rows), topic
            assert all(math.isfinite(v) for row in rows for v in row), topic
            if topic not in {"mediation", "moderation"}:
                assert all(v in {0, 1} for row in rows for v in row), topic
                assert all({row[i] for row in rows} == {0, 1} for i in range(columns)), topic
            assert hashlib.sha256(path.read_bytes()).hexdigest() == a["files"][topic]["sha256"]
    checked_links = 0
    for path in ROOT.rglob("*.md"):
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", path.read_text()):
            if target.startswith(("https://", "http://", "mailto:", "#")):
                continue
            destination = path.parent / unquote(target.split("#", 1)[0])
            assert destination.exists(), f"broken link in {path.name}: {target}"
            checked_links += 1
    for topic in EXPECTED_COLUMNS:
        inp = ROOT / "examples" / topic / "model.inp"
        assert inp.is_file(), topic
        assert "FILE = synthetic.dat;" in inp.read_text(), topic
        assert all(len(line) <= 90 for line in inp.read_text().splitlines()), f"long Mplus line: {topic}"
    print(json.dumps({"status": "PASS", "synthetic_examples": 5, "rows_each": 1200,
                      "deterministic": True, "local_links_checked": checked_links,
                      "mplus_estimation": "NOT_RUN"}, indent=2))


if __name__ == "__main__":
    main()
