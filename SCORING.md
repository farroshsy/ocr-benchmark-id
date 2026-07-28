# Scoring rules

**Published before any result was produced.** These rules were fixed first
precisely so they could not be adjusted to flatter a particular system,
including the author's own.

Version 1.0.

---

## 1. What is scored

Per document, per field. A system submits, for each image, a value for each
field or an explicit abstention.

Fields for KTP v1:

| field | type |
| --- | --- |
| `nik` | 16 digits |
| `nama` | free text |
| `tempat_lahir` | free text |
| `tanggal_lahir` | date |
| `jenis_kelamin` | closed set |
| `alamat` | free text |
| `agama` | closed set |
| `status_perkawinan` | closed set |
| `pekerjaan` | free text |
| `kewarganegaraan` | closed set |

## 2. Normalisation applied before comparison

Applied identically to prediction and ground truth:

- Trim, collapse internal whitespace to single spaces
- Uppercase
- Strip the characters `. , ' " -` **except** inside `nik`, where every
  character is significant

Anything not listed here is **not** normalised. In particular, transposed
digits and missing characters are errors, not near-misses.

## 3. The three outcomes

Every field lands in exactly one bucket:

- **correct** — normalised prediction equals normalised truth
- **wrong** — a value was given and it does not match
- **abstained** — the system explicitly declined to answer

## 4. Abstention is not an error

This is the rule that matters most, and the one most existing comparisons get
backwards.

A system that says *"I could not read this"* has behaved correctly. A system
that invents a plausible NIK has behaved dangerously. On identity verification,
a confident wrong answer costs far more than a refusal — the refusal routes to
a human, the wrong answer does not.

So the headline metric is not accuracy over all fields. It is:

```
precision = correct / (correct + wrong)      # of the answers given, how many were right
coverage  = (correct + wrong) / total        # how often it was willing to answer
```

Both must be reported. Neither alone is meaningful: a system that abstains on
everything scores precision 1.00 at coverage 0.00, and a system that guesses
everything scores high coverage with poor precision.

**A submission reporting only one of the two is not accepted.**

Accuracy over all fields (`correct / total`) may be reported as a third number,
but it is not the ranking metric.

## 5. Tiers

Not all fields carry equal consequence. Results are reported per tier as well
as overall.

- **Tier 1** — `nik`, `nama`, `tanggal_lahir`. A wrong value here fails an
  onboarding check.
- **Tier 2** — everything else.

## 6. Ambiguous ground truth

Where two careful annotators disagree about what a card says, the field is
marked `ambiguous` in the corpus and **excluded from scoring entirely** — from
numerator and denominator both.

The count of excluded fields is published alongside every result. A benchmark
that hides its ambiguous cases is overstating everyone's score.

## 7. What this benchmark does not measure

Stated plainly, because a benchmark that oversells itself is worse than none:

- **Speed, cost, and memory.** Not measured.
- **Real-world performance.** The public corpus is synthetic. Synthetic
  performance is a proxy, and the size of the gap is an open question — see
  `corpus/README.md`.
- **Robustness to adversarial input.** Forged or tampered documents are out of
  scope.
- **Anything about SIM, STNK or KIR.** v1 is KTP only.

## 8. Changes to these rules

Any change bumps the version and re-scores every published result under the new
version. Old results stay published under their old version rather than being
quietly restated.
