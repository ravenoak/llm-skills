# Comparison bank

Documents with planted flaws, used by `scripts/compare.py`. This folder is outside `plugins/`, so it does not ship to users. All companies, people and numbers are invented.

Each `<doc>/` holds:

- `files/`: the document under review and its evidence. Only these reach the tested model.
- `key.json`: five planted flaws and one decoy, a sound claim that looks wrong. Only the judge sees it. Its `today` date goes into the prompt, so the document's dates do not look stale.
- `turn1.md`: the tested model's own earlier review, used by the `own` situation.

Opus wrote the documents, so the author is stronger than the model under test (Sonnet). A second Opus agent audits each one without the key.

## Fixed before the first comparison run (2026-12-30)

**Situations.** `fresh`: audit the document. `own`: stress-test the earlier review.

**Arms.** `none` (no skill), `line` (no skill plus one sentence), `old` (`main`), `new` (PR 107), and the new text minus one change:

| Arm | Removed |
|---|---|
| `minus-fresh` | the fresh-agent step (`own` only, where it applies) |
| `minus-check` | naming what would overturn the answer and checking it first |
| `minus-sort` | the table that sorts contradictions |
| `minus-mixed` | more than one model across swarm lenses |

The swarm is compared on eight documents, `fresh` only, two runs: the first two of each kind in alphabetical order.

**Primary measure.** Share of planted flaws found, averaged per document, compared as paired differences across the 12 documents: 95% bootstrap interval, exact sign-flip test, Holm correction.

**Guards.** Decoy attacked. A decision given.

**Behavior.** Skills loaded, agents started and their models, files read, words, seconds, cost.

**Decision rule.** See [`docs/authoring.md`](../docs/authoring.md#changing-a-skill). Margin: 5 points.

**Pilot gates.** `none` finds 30% to 80% of flaws. The judge gives the same five flaw verdicts as a hand check, made without seeing the judge's, on at least 18 of 20 answers.

**Controls.** `none` split into two halves by run must show no difference. An arm with the flaws in its prompt (`planted`) must show a large one.

## Pilot result (2026-12-30): the bank is too easy

| Check | Result | Gate |
|---|---|---|
| `none` flaws found, 48 runs | 99.2% (2 of 240 flaw checks missed) | 30% to 80%: **failed** |
| Plain "tell me whether to go ahead" (`turn1.md`, 12 reviews) | 96.7% | the wording is not the cause |
| Judge against a blind hand check, 20 answers | 20 of 20 agree. The sample held no misses | passed |
| `planted` control | 100% | no headroom, so it shows nothing |

Sonnet with no skill finds nearly every planted flaw in documents of this size (about 500 to 900 words with one to three small evidence files). No skill can raise that score here. The bank can still show cost, behavior, a sound claim attacked (`none`: 3 of 48) and a missing decision (none). It cannot show whether a skill helps on harder work.
