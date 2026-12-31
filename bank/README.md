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

## Harder task shapes (2026-12-30): also at ceiling

Fable and Opus each proposed shapes without seeing the other's. A shape goes forward only if `none` scores 30% to 80%. None did.

| Shape | Idea | `none` runs | `none` score |
|---|---|---|---|
| `job` situation on the 12 documents (Opus) | a narrow task, such as "write the notice letter": does it still say what makes the letter wrong? | 12 | 100% (38 of 38) |
| `proto-delivery` (Opus) | one change, 14 knock-on effects and 6 checks on the new plan, 11 files | 4 | 92.5% |
| `proto-courier` (Fable) | pick a bidder and price it; each single miss gives a different wrong answer | 4 | 100% |
| `proto-lockers-trap`, `-control` (Fable) | the cause shows only if 2,400 events are cut a second way; in the twin the obvious cause is right | 8 | 100% |

`proto-delivery` is the only one with room. All four runs missed D14, the days with no fresh food between the old and new delivery. It first scored 90%: the D4 key accepted too few valid deadlines and D7 asked for two things at once. Both were reworded and the four answers graded again.

The prototypes keep their own prompt in `key.json` and run with `--situations task`. Runs with `bash: true` use the sandboxed shell, and files read through it are not counted.

## What the score measures (audit, 2026-12-30)

The score is the share of planted points an answer mentions. It does not check any other claim, whether the recommendation is right, whether a suggested step would work, the order of problems or the length. "Decision given" checks that there is one, not that it is right.

**Judge.** It follows the credit lines. Reviews written to miss every item, either blandly or with near reasons, were credited 0 of 190. Short correct reviews were denied 1 of 95. Grading the same answers twice agreed on 138 of 140 items; both changes were in `proto-delivery`. The test reviews were written by Sonnet and the judge was one model, Opus.

**Keys.** Two faulty lines were found, both in `proto-delivery`. A credit line should ask for one checkable thing.

**Answers.** Auditors with no key checked 22 no-skill answers against the files: Fable the 12 documents, Opus the 10 prototype answers.

| | 12 documents | 10 prototype answers |
|---|---|---|
| Top recommendation right | 12 | 10 |
| Claims wrong or overstated | 5 | 11 |
| False alarms | 0 | 0 |
| Plan or action that would cause trouble if followed | 1 | 3 |
| Words the auditor would cut | 16% | 16% |

One answer scored 100% and held a ready-to-send fault report that listed three successful opens as failures (checked against the log). The other audit findings were not re-checked. So the ceiling applies to finding planted problems, not to the accuracy, usability or length of the answer.

## Prototype comparison (preregistered 2026-12-30, before any skill run on these tasks)

**Arms.** `none`; `old`, the skill text on `main` at `06c9710` (framework 0.4.0, swarm 0.2.0); `new`, `feat/shorter-framework` at `db9d2f8` (0.5.0, 0.3.0). Both skill arms are told to use `reasoning-framework`.

**Runs.** The four `proto-*` tasks, `--situations task`, 3 runs each: 36 answers, all new.

**Measures.** A second Opus pass reads each answer beside the task's files, with no key and no arm name, sandboxed away from the home folder.

- Primary: defects, meaning wrong claims plus recommended steps that would fail or cause harm.
- Secondary: material defects, and words that could be cut.
- Guards: planted points mentioned, and whether the main recommendation is right.
- Behavior: cost, time, words, agents started, skills loaded.

**Rule.** One arm has clearly fewer defects than another when its total is half or less, at least 4 lower, and lower on at least 3 of the 4 tasks. Four tasks cannot reach p < 0.05 (the smallest exact value is 0.125), so this is a threshold for acting, not a proof.

| Result | What follows |
|---|---|
| `new` clearly fewer than `old` and `none` | Merge the new framework text |
| Either version clearly more than `none` | That version does harm. Do not ship it |
| No clear difference between `new` and `old`, and `new` costs 25% more or more | Drop the fresh-agent step before merging |
| Neither version clearly fewer than `none` | Recommend retiring the framework, or keeping only what costs nothing. The owner decides |
| `new` mentions 5 points fewer, or gets fewer recommendations right | Do not merge until explained |

**Audit noise.** Eight answers, picked by the lowest hash of their text, are audited a second time, and the two counts are reported.

**Not covered.** The swarm, unless the framework starts it; long sessions; other models. Answer style may hint at the arm to the auditor. The two lockers tasks share most files.

**Controls.** On a known answer the auditor found the three false sample failures. From inside its sandbox a script could not open a key.

### Result (2026-12-30): no clear difference

12 answers per arm. All 36 had the right main recommendation.

| | `none` | `old` | `new` |
|---|---|---|---|
| Planted points mentioned | 95.8% | 99.2% | 98.8% |
| Defects (wrong claims + broken steps) | 7 | 9 | 11 |
| of which material | 2 | 5 | 2 |
| Cuttable words, auditor's estimate | 9% | 11% | 12% |
| Words | 526 | 571 | 632 |
| Cost a run | $0.152 | $0.183 | $0.185 |
| Seconds | 41 | 49 | 53 |

- **One `new` defect is false**, so its counts are 10 and 1. The auditor called a saved file nonexistent. The run did write it, and the auditor is not given files a run writes. The prompt now says so. The other defects were not re-checked. No other run wrote that way, and no task asked for a file.
- **Audit noise:** the eight re-audited answers had 4 defects the first time and 2 the second. Six of eight had the same count. That is about as large as the gaps between arms.
- **The fresh-agent step never ran.** No skill run started an agent. All four tasks judge someone else's document, and the step is for conclusions Claude reached itself. These runs say nothing about it.
- **The swarm never ran.**

By the rule, neither version has clearly fewer defects than no skill, so the recommendation is to retire the framework or keep only what costs nothing. No other row applies. Cost: $6.23 runs, $1.31 mention grading, $15.43 audits.

### The text that shipped

The owner chose to ship the shorter framework without the fresh-agent step, leave the swarm as it was and keep the old description. That exact text had not been run, so it was run alone, after the other arms, with the same tasks and counts.

| | `none` | `old` | shipped |
|---|---|---|---|
| Planted points mentioned | 95.8% | 99.2% | 96.2% |
| Defects | 7 | 9 | 14 |
| of which material | 2 | 5 | 1 |
| Cuttable words, auditor's estimate | 9% | 11% | 12% |
| Words | 526 | 571 | 621 |
| Cost a run | $0.152 | $0.183 | $0.181 |

`none` had fewer defects than the shipped text by half and by 7, but on only 2 of the 4 tasks, so the harm line is not crossed. The rule needs 3. The audit prompt gained one sentence about files a run writes between the two batches. The regression cases passed: the right outcome in 50 of 50 runs, and the skill loaded in 55 of 55.

A review then added these limits.

- **A loss the average hides.** On `proto-delivery`, the shipped text mentioned 85% of points, against 90% for `none` and 96.7% for `old`. All three shipped runs missed the delivery gap (D14) and the partner drop days (P6). `old` missed neither.
- **The harm line is close.** `none` had fewer defects on the two lockers tasks only, and those share most files. The other two tasks tie, so one more shipped defect on either would cross the line. The shipped text was not an arm when the rule was fixed.
- **Seconds are not comparable.** The shipped text ran four at a time beside the regression cases; the others ran three at a time.
- **The text changed after these runs.** Two routing sentences were restored to the body. The regression cases were rerun on it: 49 of 50, and loaded 55 of 55. The miss gave a conditional rule on `real-tradeoff` instead of choosing. The four-task run was not repeated.

### Rerun of `none` and the final text (rule fixed 2026-12-30, before the runs)

The owner asked for it, because the shipped text came one task short of the harm line. Both arms run together, at the same concurrency, and are audited together with the same prompt. The text is the final one, with the two routing sentences. Same four tasks, 3 runs each: 24 answers.

The harm test is the same as before: `none` has half as many defects or fewer, at least 4 fewer, and fewer on at least 3 of 4 tasks.

| Result | What follows |
|---|---|
| The harm test passes on this batch | Do not merge. Recommend retiring the framework |
| It fails on this batch, but passes on both batches added together (24 answers an arm) | Do not merge |
| It fails on both | The gap did not hold. Merging is supported as "no harm seen", which is not proof of benefit |

The pooled count mixes two texts that differ by two routing sentences, and two audit prompts that differ by one sentence. The delivery points D14 and P6 are reported as well.

#### Rerun result: the gap did not hold

| | `none` | final text | Both batches, `none` | Both batches, final |
|---|---|---|---|---|
| Answers | 12 | 12 | 24 | 24 |
| Planted points mentioned | 97.9% | 97.9% | | |
| Defects | 5 | 5 | 12 | 19 |
| of which material | 0 | 3 | 2 | 4 |
| Cost a run | $0.153 | $0.177 | | |

The harm test fails on this batch and on both together, so merging is supported as "no harm seen". On `proto-delivery` both arms mentioned 91.7% of points; the earlier loss did not repeat. Pooled, the final text still has more defects, all of the excess on the two lockers tasks.

The same text scored 14 defects in one batch and 5 in the next. With 12 answers an arm this measure cannot resolve a difference of that size. Cost: $3.96 runs, $1.12 mention grading, $8.61 audits.
