# ocr-benchmark-id

A public benchmark for OCR on Indonesian identity documents.

There is no shared test set, no shared definition of a correct field, and no way
to check any vendor's published accuracy claim. So the simplest question a buyer
has — *which of these actually works on a photographed KTP?* — has no answer.
This is an attempt at one.

## Conflict of interest, stated first

**The author builds Indonesian document OCR commercially**
([computervision-api-system](https://github.com/farroshsy/computervision-api-system)).
A benchmark whose author competes on it is suspect by default. The safeguards:

- The scoring rules were published **before any result was produced** — see
  `SCORING.md`, versioned and dated in git history
- The author's own system is scored by the same rules, with no special treatment
- Submissions are open; anyone can beat it
- Every rule change bumps the version and re-scores everything

Judge those safeguards rather than taking the claim on trust.

## The rule that matters

**Abstention is not an error.**

A system that says *"I could not read this"* behaved correctly. A system that
invents a plausible NIK behaved dangerously. On identity verification a
confident wrong answer costs far more than a refusal — the refusal routes to a
human, the wrong answer does not.

So the ranking metric is **precision and coverage together**, never accuracy
alone:

```
precision = correct / (correct + wrong)     of the answers given, how many were right
coverage  = (correct + wrong) / total       how often it was willing to answer
```

Reporting one without the other is not accepted. Here is why, from the two demo
systems in `results/`:

| system | precision | coverage | accuracy |
| --- | --- | --- | --- |
| always answers | 0.699 | 1.000 | 0.699 |
| abstains when unsure | 0.953 | 0.609 | 0.581 |

Ranked on accuracy, the guesser wins. It is also the system you would never put
near a real onboarding flow.

## Usage

```bash
python -m bench.generate.synthetic --count 300 --out corpus/ktp   # build corpus
python -m bench.score.selftest                                    # verify both
python -m bench.score.score --submission results/yours.json --name yours
```

Submission format is JSON keyed by image filename; `null` or an omitted key
means abstention. See `bench/score/score.py`.

## Status

v1 is KTP only, synthetic corpus, ground truth generated and verified. Card
**rendering** (turning ground truth into images with realistic skew, glare and
crop) is the next piece, and it is what makes baseline OCR results possible.

Nothing has been scored yet beyond the two demo systems, which exist only to
show the metric behaving as intended.

## Documents

- `SCORING.md` — the rules, v1.0, published before results
- `corpus/README.md` — why the corpus is synthetic and what that costs
- `SPEC.md` — scope and definition of done

## Leaderboard

Static page, generated from committed JSON only:

```bash
python -m bench.score.build_site   # -> site/index.html
```

No template rows and no placeholder entries. If nothing has been scored the page
says so — a leaderboard showing invented entries would undermine the only thing
this benchmark is for.

Ranked by **precision, then coverage**. Never by accuracy: see the table on the
page for why the worse system wins that ranking.

Deploys on Vercel as-is (`vercel.json` runs the generator at build time).
