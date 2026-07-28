# ocr-benchmark-id — a public benchmark for Indonesian document OCR

**Type:** reference / credibility project
**Primary metric:** adoption — do other people submit results to it?
**Status:** not started

---

## The gap

There is no good public benchmark for OCR on Indonesian identity and vehicle
documents. Vendors publish accuracy numbers with no shared test set, no shared
definition of a correct field, and no way for anyone to check them.

That means nobody can answer the simplest question a buyer has: which of these
actually works on a photographed KTP?

## The idea

Build the benchmark. A labelled corpus, a precise evaluation definition, a
reference implementation, and a public leaderboard.

**Whoever builds the benchmark for a domain becomes a reference point in it.**
You already have the hardest part: knowing what "correct" means for KTP, SIM,
STNK and KIR, field by field, including the cases where the document itself is
ambiguous.

## ⚠️ The corpus is the whole ethical problem — read before starting

**Do not publish real identity documents. Ever. Under any consent regime.**
A public corpus of real KTPs would be a permanent, irrevocable harm to real
people, and no research value justifies it.

Two acceptable routes:

1. **Synthetic documents.** Generate cards with fabricated but structurally
   valid data — valid NIK arithmetic, real region codes, plausible names.
   You already have the generation groundwork. Fully publishable, no consent
   needed, no privacy risk. **This is the recommended route.**
2. **A private held-out set** of real documents that never leaves your machine,
   used only to report how well synthetic performance predicts real
   performance. Publish the *correlation*, never the data.

The gap between synthetic and real performance is itself a finding worth
publishing, and it is the honest caveat the benchmark needs.

## What to define precisely

The definitions are the contribution. Most accuracy disputes are definitional,
not empirical:

- Is a field with correct digits but wrong spacing correct?
- Is a partially-read field wrong, or is it "abstained"?
- **Does refusing to answer count as an error?** Your own system returns
  `needs_review`. A benchmark that scores abstention as failure punishes the
  safest behaviour, which is exactly backwards for identity verification.
- How are the ambiguous cases scored — the ones where two careful humans
  disagree about what the card says?

Publish the per-field scoring rules before publishing any result.

## Scope for v1

- One document type (KTP is the obvious start)
- 200-500 synthetic cards spanning realistic capture conditions: skew, glare,
  partial crop, low light, thumb over a corner
- A scoring script with the abstention rule made explicit
- Baseline results for two or three freely available OCR engines
- Your own system scored by the same rules, with no special treatment

## The conflict of interest, handled openly

You build document OCR commercially. A benchmark whose author also competes on
it is suspect by default. Handle it the way you handle everything else:

- Say it in the README, in the first paragraph
- Publish scoring rules before results
- Score your own system last and report it with no framing advantage
- Make submission open so anyone can beat you

Doing this well is itself a credibility artifact. Doing it badly poisons the
whole project.

## Time

4-6 weeks part-time for v1.

## Definition of done

Someone other than you submits a result.
