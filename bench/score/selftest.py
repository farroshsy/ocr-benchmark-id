#!/usr/bin/env python3
"""Checks on the corpus and the scorer. Run before trusting any result.

Two things are verified:

1. The corpus is internally coherent — the birth date embedded in each NIK
   matches the printed birth date, with the +40 female convention applied.
   A corpus with incoherent NIKs would punish systems that correctly use NIK
   arithmetic to repair fields, which is the opposite of the intent.

2. The scorer treats abstention the way SCORING.md says it does.
"""
import csv, sys
from pathlib import Path
from bench.score.score import score

def check_corpus(truth_path: Path) -> list[str]:
    problems = []
    with open(truth_path, encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for r in rows:
        nik, dob, sex = r["nik"], r["tanggal_lahir"], r["jenis_kelamin"]
        if len(nik) != 16 or not nik.isdigit():
            problems.append(f"{r['image']}: NIK not 16 digits")
            continue
        dd, mm, yy = int(nik[6:8]), int(nik[8:10]), int(nik[10:12])
        female = dd > 40
        if female:
            dd -= 40
        p_d, p_m, p_y = (int(x) for x in dob.split("-"))
        if (dd, mm, yy) != (p_d, p_m, p_y % 100):
            problems.append(f"{r['image']}: NIK date {dd:02d}-{mm:02d}-{yy:02d} != printed {dob}")
        if female != (sex == "PEREMPUAN"):
            problems.append(f"{r['image']}: +40 convention disagrees with {sex}")
    return problems

def check_scorer() -> list[str]:
    truth = [{"image": "a.png", "nik": "3578121708950001", "nama": "BUDI",
              "tempat_lahir": "SURABAYA", "tanggal_lahir": "17-08-1995",
              "jenis_kelamin": "LAKI-LAKI", "alamat": "JL. MERDEKA NO. 1",
              "agama": "ISLAM", "status_perkawinan": "KAWIN",
              "pekerjaan": "GURU", "kewarganegaraan": "WNI"}]
    problems = []

    # Abstaining on everything: precision undefined-but-perfect, coverage 0.
    r = score(truth, {"a.png": {}})
    if r["overall"]["coverage"] != 0.0:
        problems.append(f"all-abstain coverage should be 0.0, got {r['overall']['coverage']}")
    if r["overall"]["abstained"] != 10:
        problems.append(f"all-abstain should abstain on 10 fields, got {r['overall']['abstained']}")

    # A perfect submission.
    r = score(truth, {"a.png": dict(truth[0])})
    if r["overall"]["precision"] != 1.0 or r["overall"]["coverage"] != 1.0:
        problems.append("perfect submission should score precision 1.0 coverage 1.0")

    # Guessing wrong is worse than abstaining: same coverage, lower precision.
    wrong = dict(truth[0]); wrong["nik"] = "3578121708950009"
    r_wrong = score(truth, {"a.png": wrong})
    abstain = dict(truth[0]); abstain["nik"] = None
    r_abs = score(truth, {"a.png": abstain})
    if not (r_wrong["overall"]["precision"] < r_abs["overall"]["precision"]):
        problems.append("a wrong answer should score lower precision than abstaining")

    # Normalisation must not rescue a transposed NIK digit.
    tr = dict(truth[0]); tr["nik"] = "3578121708950010"
    if score(truth, {"a.png": tr})["overall"]["wrong"] != 1:
        problems.append("transposed NIK digits must count as wrong")
    return problems

def main() -> int:
    problems = check_corpus(Path("corpus/ktp/truth.csv")) + check_scorer()
    if problems:
        print(f"FAIL — {len(problems)} problem(s)")
        for p in problems[:20]:
            print("  ", p)
        return 1
    print("OK — corpus coherent, scorer honours SCORING.md")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
