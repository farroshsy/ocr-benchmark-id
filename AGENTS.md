# ocr-benchmark-id

**Type:** reference / credibility project
**Primary metric:** adoption — do other people submit results to it?
**Status:** not started
## Working agreement

You are building this with Farros. Read `SPEC.md` first — it defines what this
project is and, more importantly, what it must not become.

### The standard this work is held to

Farros's public work has one consistent property: **it publishes the number
that weakens the claim.** His tutoring system warns that its own headline result
is partly a Simpson's-paradox aggregate. His transfer analysis states that the
confounds are larger than the effect. His OCR docs report the weakest doctype
alongside the best one. This is the reputation the project exists to extend, and
a single inflated claim costs more than the project is worth.

Concretely:

1. **Never state a number you have not verified.** If a figure comes from a
   document you cannot check, mark it unverified and say where it came from.
2. **State scope with every claim.** "33% to 100%" is false without
   "on plate extraction specifically". Precision about what a result covers is
   not pedantry, it is the product.
3. **Report the limits unprompted.** Every result section needs its "what this
   does not show" counterpart. If you cannot write one, you do not understand
   the result yet.
4. **Negative results get written down, not deleted.** An experiment that
   failed and went unlogged is one somebody runs again next quarter.
5. **Pre-register decisions that could bend toward a flattering answer.**
   Write the rule down before you look at the data.

### Working style

- Small commits with real messages. The commit history is part of the evidence
  that this was sustained work rather than one weekend.
- Ask before adding a dependency, a service, or a data store.
- If the spec is wrong, say so and stop. Do not build the wrong thing well.
- Do not invent example data, results, or metrics — not even as placeholders.
  A fabricated number has a way of surviving into production copy.

### Before you claim the project is done

Re-read the "definition of done" in `SPEC.md`. It is deliberately narrow. A
half-built version of the full vision is worth less than the small thing
finished.
