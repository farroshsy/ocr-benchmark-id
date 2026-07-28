# Corpus

## Everything here is synthetic

Every card is fabricated. No real person's data is present, and none may be
added. A public corpus of real Indonesian identity documents would be a
permanent, irrevocable harm to real people, and no benchmark result justifies
it. This is not a policy that gets revisited.

The data is *structurally* real: valid province and regency codes, NIKs whose
embedded birth date matches the printed one, the +40 female day convention
applied correctly, and closed-vocabulary fields drawn from the real permitted
values. `bench/score/selftest.py` verifies this coherence and fails if it
breaks.

That coherence matters. A system can legitimately use NIK arithmetic to
cross-check or repair other fields — an incoherent corpus would punish exactly
the technique worth rewarding.

## Regenerating

```bash
python -m bench.generate.synthetic --count 300 --out corpus/ktp
```

The seed is fixed, so the same command reproduces the same corpus. Changing the
seed produces a different corpus and invalidates comparison with published
results.

## The open question: does synthetic predict real?

Unknown, and the honest answer is that this benchmark cannot tell you.

Synthetic cards are rendered cleanly. Real KTPs arrive skewed, glared, partially
cropped, and photographed under a ceiling light at an angle. A system that does
well here may do considerably worse in production.

The intended way to close this gap without publishing anyone's documents:

1. Keep a **private** held-out set of real cards that never leaves one machine
2. Score systems on both
3. Publish only the **correlation** between synthetic and real performance —
   never the data, never an individual real result

Until that is done, treat every number produced here as a lower bound on
difficulty, and say so when citing it.
