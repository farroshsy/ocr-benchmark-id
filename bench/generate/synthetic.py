#!/usr/bin/env python3
"""Generate synthetic KTP cards with structurally valid, fabricated data.

Every card is fake. No real person's data is used, and none should ever be
added: a public corpus of real identity documents is permanent, irrevocable
harm to real people, and no benchmark result justifies it.

What "structurally valid" means here:
  - the NIK encodes a real province and regency code
  - the NIK's embedded birth date matches the printed birth date
  - the +40 day convention for female holders is applied correctly
  - closed-vocabulary fields draw from the real permitted values

That matters because a system can legitimately use NIK arithmetic to repair
other fields. A corpus with incoherent NIKs would punish exactly the technique
worth rewarding.

Usage:
    python -m bench.generate.synthetic --count 300 --out corpus/ktp
"""

from __future__ import annotations

import argparse
import csv
import json
import random
from dataclasses import dataclass, asdict
from pathlib import Path

from bench.generate.regions import PROVINCES, REGENCIES
from bench.generate.vocab import (
    AGAMA,
    FIRST_NAMES_F,
    FIRST_NAMES_M,
    JENIS_KELAMIN,
    KEWARGANEGARAAN,
    PEKERJAAN,
    STATUS_PERKAWINAN,
    STREETS,
    SURNAMES,
)

MONTHS = [
    "JANUARI", "FEBRUARI", "MARET", "APRIL", "MEI", "JUNI",
    "JULI", "AGUSTUS", "SEPTEMBER", "OKTOBER", "NOVEMBER", "DESEMBER",
]


@dataclass
class Card:
    """Ground truth for one synthetic card. Field names match SCORING.md."""

    image: str
    nik: str
    nama: str
    tempat_lahir: str
    tanggal_lahir: str  # DD-MM-YYYY as printed
    jenis_kelamin: str
    alamat: str
    agama: str
    status_perkawinan: str
    pekerjaan: str
    kewarganegaraan: str


def _days_in_month(month: int, year: int) -> int:
    if month == 2:
        leap = year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
        return 29 if leap else 28
    return 30 if month in (4, 6, 9, 11) else 31


def make_card(rng: random.Random, index: int) -> Card:
    regency_code = rng.choice(list(REGENCIES))
    province_code = regency_code[:2]
    regency_name = REGENCIES[regency_code]
    province_name = PROVINCES[province_code]

    is_female = rng.random() < 0.5
    year = rng.randint(1960, 2006)
    month = rng.randint(1, 12)
    day = rng.randint(1, _days_in_month(month, year))

    # The NIK carries the birth date, with +40 on the day for female holders.
    nik_day = day + 40 if is_female else day
    district = f"{rng.randint(1, 30):02d}"
    serial = f"{rng.randint(1, 9999):04d}"
    nik = (
        f"{regency_code}{district}"
        f"{nik_day:02d}{month:02d}{year % 100:02d}"
        f"{serial}"
    )

    first = rng.choice(FIRST_NAMES_F if is_female else FIRST_NAMES_M)
    nama = f"{first} {rng.choice(SURNAMES)}".upper()

    alamat = f"JL. {rng.choice(STREETS)} NO. {rng.randint(1, 220)}".upper()

    return Card(
        image=f"ktp_{index:04d}.png",
        nik=nik,
        nama=nama,
        # Birthplace is a real regency name, minus the KAB./KOTA prefix.
        tempat_lahir=regency_name.replace("KAB. ", "").replace("KOTA ", ""),
        tanggal_lahir=f"{day:02d}-{month:02d}-{year}",
        jenis_kelamin=JENIS_KELAMIN[1] if is_female else JENIS_KELAMIN[0],
        alamat=alamat,
        agama=rng.choice(AGAMA),
        status_perkawinan=rng.choice(STATUS_PERKAWINAN),
        pekerjaan=rng.choice(PEKERJAAN),
        kewarganegaraan=KEWARGANEGARAAN[0],
        # province_name is intentionally unused on the card face: a KTP prints
        # the province in the header, which v1 does not score.
    )


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--count", type=int, default=300)
    ap.add_argument("--out", type=Path, default=Path("corpus/ktp"))
    ap.add_argument(
        "--seed",
        type=int,
        default=20260728,
        help="Fixed so the corpus is reproducible. Changing it changes the corpus.",
    )
    args = ap.parse_args()

    rng = random.Random(args.seed)
    args.out.mkdir(parents=True, exist_ok=True)

    cards = [make_card(rng, i) for i in range(args.count)]

    truth_path = args.out / "truth.csv"
    with open(truth_path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(asdict(cards[0])))
        writer.writeheader()
        for c in cards:
            writer.writerow(asdict(c))

    meta = {
        "version": "1.0",
        "seed": args.seed,
        "count": len(cards),
        "document_type": "KTP",
        "synthetic": True,
        "note": (
            "Every card is fabricated. No real identity data is present. "
            "Rendering is a separate step; this file is the ground truth."
        ),
    }
    (args.out / "meta.json").write_text(json.dumps(meta, indent=2) + "\n")

    print(f"{len(cards)} cards -> {truth_path}")
    print(f"seed {args.seed} — rerun with the same seed to regenerate identically")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
