#!/usr/bin/env python3
"""Score a submission against the corpus ground truth.

Implements SCORING.md v1.0 exactly. If this file and SCORING.md ever disagree,
SCORING.md is authoritative and this is a bug.

Submission format — JSON, one object per image:

    {
      "ktp_0001.png": {"nik": "3578121708950001", "nama": "BUDI SETIAWAN", ...},
      "ktp_0002.png": {"nik": null, "nama": "AYU WIJAYA", ...}
    }

`null` or a missing key means the system abstained on that field. That is a
first-class outcome, not a failure — see SCORING.md §4.

Usage:
    python -m bench.score.score --truth corpus/ktp/truth.csv \
        --submission results/tesseract.json --name tesseract
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path

SCORING_VERSION = "1.0"

FIELDS = [
    "nik", "nama", "tempat_lahir", "tanggal_lahir", "jenis_kelamin",
    "alamat", "agama", "status_perkawinan", "pekerjaan", "kewarganegaraan",
]

TIER_1 = {"nik", "nama", "tanggal_lahir"}

# Marker a corpus may use for a field two annotators could not agree on.
AMBIGUOUS = "__AMBIGUOUS__"

_STRIP = re.compile(r"[.,'\"-]")


def normalise(value: str, field: str) -> str:
    """SCORING.md §2. Every character in `nik` is significant."""
    s = str(value or "").strip().upper()
    s = re.sub(r"\s+", " ", s)
    if field != "nik":
        s = _STRIP.sub("", s)
        s = re.sub(r"\s+", " ", s).strip()
    return s


def score(truth_rows: list[dict], submission: dict) -> dict:
    buckets = {
        f: {"correct": 0, "wrong": 0, "abstained": 0, "ambiguous": 0}
        for f in FIELDS
    }
    missing_images = []

    for row in truth_rows:
        image = row["image"]
        pred_row = submission.get(image)
        if pred_row is None:
            missing_images.append(image)
            pred_row = {}

        for field in FIELDS:
            truth = row.get(field, "")
            if truth == AMBIGUOUS:
                # Excluded from numerator and denominator both. §6.
                buckets[field]["ambiguous"] += 1
                continue

            pred = pred_row.get(field)
            if pred is None or str(pred).strip() == "":
                buckets[field]["abstained"] += 1
            elif normalise(pred, field) == normalise(truth, field):
                buckets[field]["correct"] += 1
            else:
                buckets[field]["wrong"] += 1

    def agg(fields: set[str] | list[str]) -> dict:
        c = sum(buckets[f]["correct"] for f in fields)
        w = sum(buckets[f]["wrong"] for f in fields)
        a = sum(buckets[f]["abstained"] for f in fields)
        amb = sum(buckets[f]["ambiguous"] for f in fields)
        answered = c + w
        scored = c + w + a  # ambiguous excluded, §6
        return {
            "correct": c,
            "wrong": w,
            "abstained": a,
            "ambiguous_excluded": amb,
            # Both are required. Neither is meaningful alone. §4
            "precision": round(c / answered, 4) if answered else None,
            "coverage": round(answered / scored, 4) if scored else None,
            "accuracy": round(c / scored, 4) if scored else None,
        }

    return {
        "scoring_version": SCORING_VERSION,
        "overall": agg(FIELDS),
        "tier_1": agg(TIER_1),
        "tier_2": agg([f for f in FIELDS if f not in TIER_1]),
        "per_field": {f: agg([f]) for f in FIELDS},
        "images_missing_from_submission": missing_images,
    }


def render(name: str, result: dict) -> str:
    o = result["overall"]
    t1 = result["tier_1"]
    lines = [
        f"{name}  (SCORING.md v{result['scoring_version']})",
        "",
        f"  overall   precision {o['precision']}   coverage {o['coverage']}"
        f"   accuracy {o['accuracy']}",
        f"  tier 1    precision {t1['precision']}   coverage {t1['coverage']}"
        f"   accuracy {t1['accuracy']}",
        "",
        f"  correct {o['correct']}  wrong {o['wrong']}  abstained {o['abstained']}"
        f"  ambiguous-excluded {o['ambiguous_excluded']}",
    ]
    if result["images_missing_from_submission"]:
        n = len(result["images_missing_from_submission"])
        lines += ["", f"  WARNING: {n} images absent from submission —"
                      " counted as abstention on every field"]
    lines += [
        "",
        "  Precision and coverage must be quoted together. A system that",
        "  abstains on everything reaches precision 1.00 at coverage 0.00.",
    ]
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--truth", type=Path, default=Path("corpus/ktp/truth.csv"))
    ap.add_argument("--submission", type=Path, required=True)
    ap.add_argument("--name", default="submission")
    ap.add_argument("--json-out", type=Path)
    args = ap.parse_args()

    with open(args.truth, encoding="utf-8") as fh:
        truth_rows = list(csv.DictReader(fh))
    submission = json.loads(args.submission.read_text(encoding="utf-8"))

    result = score(truth_rows, submission)
    print(render(args.name, result))

    if args.json_out:
        args.json_out.write_text(json.dumps(result, indent=2) + "\n")
        print(f"\n  written to {args.json_out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
