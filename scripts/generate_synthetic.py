#!/usr/bin/env python3
"""Generate teaching data from random numbers only; never read research files."""
import argparse
import hashlib
import json
from pathlib import Path
import random

SEED = 20261110
TOPICS = ("mediation", "moderation", "lta", "mover-stayer", "multiple-group")
ITEM_PROBABILITIES = ((0.12, 0.22, 0.30, 0.18), (0.80, 0.75, 0.70, 0.90))


def indicators(rng, state):
    return [int(rng.random() < p) for p in ITEM_PROBABILITIES[state]]


def next_state(rng, state, group=0):
    probability_of_one = ((0.25, 0.70), (0.45, 0.85))[group][state]
    return int(rng.random() < probability_of_one)


def rows_for(topic, rows, rng):
    for _ in range(rows):
        if topic == "mediation":
            x = rng.gauss(0, 1)
            m = 0.55 * x + rng.gauss(0, 1)
            y = 0.20 * x + 0.45 * m + rng.gauss(0, 1)
            yield [x, m, y]
        elif topic == "moderation":
            x, w = rng.gauss(0, 1), rng.gauss(0, 1)
            y = 0.35 * x + 0.25 * w + 0.40 * x * w + rng.gauss(0, 1)
            yield [x, w, y]
        else:
            group = int(rng.random() < 0.5) if topic == "multiple-group" else 0
            state = int(rng.random() < 0.45)
            result = indicators(rng, state)
            stayer = topic == "mover-stayer" and rng.random() < 0.35
            for _wave in range(2 if topic == "mover-stayer" else 1):
                if not stayer:
                    state = next_state(rng, state, group)
                result += indicators(rng, state)
            if topic == "multiple-group":
                result.append(group)
            yield result


def generate(output, rows=1200):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    manifest = {"synthetic_only": True, "seed": SEED, "rows": rows, "files": {}}
    for offset, topic in enumerate(TOPICS):
        values = list(rows_for(topic, rows, random.Random(SEED + offset)))
        text = "\n".join(" ".join(f"{v:.8f}" if isinstance(v, float) else str(v)
                                   for v in row) for row in values) + "\n"
        path = output / topic / "synthetic.dat"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="ascii")
        manifest["files"][topic] = {"columns": len(values[0]), "rows": len(values),
                                    "sha256": hashlib.sha256(text.encode("ascii")).hexdigest()}
    (output / "synthetic-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    return manifest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[1] / "examples")
    parser.add_argument("--rows", type=int, default=1200)
    args = parser.parse_args()
    if args.rows < 100:
        parser.error("use at least 100 synthetic observations")
    print(json.dumps(generate(args.output, args.rows), indent=2))
