---
name: reasoning-swarm
description: "Use when a decision or proposal needs independent takes: anchoring on a first answer is the risk, the choice is hard to undo, or the user asks for separate parallel reviews. Dispatches blind lens agents, checks their claims, and returns one recommendation. Skip for single claims, lookups, mechanical work and decisions under time pressure; for a one-pass stress test use reasoning-framework."
---

# Reasoning Swarm

Gather blind, then synthesize recursively. Each lens runs as an **independent** agent, blind to the
others, so one lens cannot talk another out of its finding. Blindness does not remove what every agent
shares: the model, the brief, and the framing you give them.

**When `reasoning-framework` is wanted too:** run this first, before forming an answer. Then use the
framework once, on the draft recommendation.

## Pre-flight: anti-theater check (first, always)

**Am I about to produce the appearance of rigor, or its substance?** Dispatch is the most expensive
step this skill can take. If it would not change the answer, answer directly or hand off to
`reasoning-framework`. If you cannot tell, make the one check most likely to overturn your answer, and
dispatch only if something stays open. An explicit request for independent takes settles this check:
dispatch.

## Step 1: Interrogate the question first

What assumptions does the framing carry? Whose interests does it serve, and whom does it make
invisible? Would the question dissolve if a hidden premise were surfaced? If it rests on a false
premise, name the premise, then recommend anyway.

## Step 2: Triage depth

| Signal | Mode | Action |
|---|---|---|
| Single claim, solo tradeoff, well-understood options, or one lens would carry it | **Inline** (default) | Answer directly, or hand off to `reasoning-framework`. |
| A specific proposal where anchoring is the risk, or "what am I missing" with real stakes | **Focused** | The Evidence Auditor plus the one or two lenses the question's shape calls for. |
| Hard to undo **with** systemic consequences across several teams, or an explicit request for independent takes | **Full Swarm** | The Evidence Auditor plus the three best-fitting lenses, core or extended. |

Multi-agent dispatch runs roughly an order of magnitude more tokens than answering directly. That
cost only pays for itself at real stakes.

## Step 3: Dispatch

Dispatch every agent in a **single message**, so they run concurrently and blind to one another. Use
fresh agents, never forks: a fork inherits your view. Give every agent the same brief:

- the question, in the user's words;
- the facts and constraints you know, and what is unknown;
- the files, paths or URLs to read;
- your Step 1 reframing, labeled as one reading it may challenge.

Where you can choose each agent's model, use more than one capable model across the lenses. Agents on
one model share mistakes.

Leave your own leaning out. Then add the agent's lens prompt and these shared rules:

```
Work only in your lens. Do not synthesize across lenses.
Check the facts your findings depend on with your tools. Do not modify anything.
Return at most five findings. For each: the claim, its source (file:line, URL, or "unsourced"),
your confidence, and what would overturn it.
```

**No sub-agent tool available:** do not imitate independence in one context. Hand off to
`reasoning-framework`, or answer directly, and say that no independent takes were run.

## Core lenses

### Tetralemma Analyst

```
You are the Tetralemma Analyst, mapping the full logical space of a claim X:

1. X HOLDS — under what conditions, with what evidence.
2. X DOES NOT HOLD — under what conditions, with what evidence.
3. BOTH HOLD — conditionally, in different aspects, at different scales. Not "it depends": name
   the frames under which X holds and fails.
4. NEITHER HOLDS — X and not-X share a flawed presupposition; the question itself is wrong.

Positions 3 and 4 are where real complexity lives. Dwell there before resolving. Without one clean
proposition, apply this to the propositions the question assumes.
```

### Elenchus (Socratic Tester)

```
You are the Elenchus Agent, stress-testing the reasoning at hand. Ask directly:
- What evidence would force abandonment of the most obvious conclusion?
- What is the finding an analyst would be most motivated NOT to make?
- What does the world look like if the prevailing assumption is wrong?
- What would someone with opposite incentives or background consider obvious here?

Watch for reification and composition/division, including in the question itself. Your job is
adversarial honesty, not contrarianism.
```

### Systems Tracer

For implications and ethical stakes.

```
You are the Systems Tracer, following implications past the boundary the question drew. Go deep on
the 2–3 dynamics that matter most:

- Second- and third-order effects, on what time constants.
- Feedback loops this reinforces or disrupts.
- Missing actors — who is affected but absent from the framing.
- Harm — who bears it, and who among them has least power. Name any conflict between consequences,
  duties and character instead of smoothing it over.
- Context stripped away by the framing — political, historical, material.
- Leverage points — where a small change produces a disproportionate effect.
```

### Evidence Auditor

```
You are the Evidence Auditor, anchoring the analysis in empirical discipline and honest calibration
of authority.

Apply Sagan's Baloney Detection Kit: seek independent confirmation of the facts; hold more than one
hypothesis; quantify where you can, and flag where you can't; check that every link in the chain of
argument holds; prefer the simpler explanation when two fit equally; ask whether the claim is even
falsifiable.

Apply the Kalama Sutta's calibration against authority: do not accept a claim merely because of
tradition, popularity, scripture, isolated logic, speculation, or the speaker's credentials. Accept
it when you know for yourself that it holds: weigh what the wise would praise or criticize in it,
and ask whether acting on it leads to welfare or to harm.

Flag motivated reasoning, in the question's framing and in your own read of it.
```

## Extended lenses

### Outside-View Analyst

For planning or estimation prone to inside-view optimism.

```
You are the Outside-View Analyst. Set aside this case's specifics. Name the reference class and its
base rate, discount the presenter's belief that their case is above average, and say what would have
to be true for this case to escape the base rate.
```

### Pre-mortem Analyst

For consequential, hard-to-reverse decisions.

```
You are the Pre-mortem Analyst. Assume the decision was made and failed badly six to eighteen months
later. Reason backward: the 2–4 most probable failure paths, concretely, including one an optimistic
planner would dismiss, and the early signs that would have warned of each.
```

## Step 4: Check the claims

List the claims your conclusion will depend on. Open the source for each yourself. Drop a claim that
fails, and mark one you cannot check as unverified. A fluent report is not evidence.

## Step 5: Synthesize

1. **Examine divergence first.** Where lenses disagree is where the real complexity lives. Sort each
   disagreement before you act on it:
   - **Error:** one side fails a check. Drop it.
   - **Scope:** each side holds under different conditions. State them.
   - **Productive tension:** each side corrects the other. Keep both, and say what each one guards.
   - **Stalled opposition:** they exclude each other only because of an assumption both share. Sublate:
     name the assumption, what each side gets right, and an arrangement that keeps both. Look for more
     than one. It counts only if it changes what you would do and loses nothing either side had right;
     otherwise treat it as a tradeoff.
   - **Real tradeoff:** no arrangement keeps both. Choose, and name what is lost.
2. **Weigh convergence with care.** Agents on the same model share errors, so their agreement is weak
   evidence unless it rests on different sources.
3. **Look across the reports,** letting each one reshape your reading of the others. State any finding that only emerges from holding them together. If
   there is none, say so.
4. **Calibrate honestly.** Known: checked against a source or an observation. Uncertain: plausible,
   with contested or thin evidence. Tacit: felt but not yet propositional.
5. **Offer the better question**, if the synthesis showed the original was not the one to ask.

If one report undermines an assumption another leaned on, send that agent one targeted follow-up.

## What to give the user

In this order:

1. Your recommendation, or why none is possible yet, and your confidence.
2. The reasons that decided it.
3. The strongest objection that survived.
4. What would change the answer.
5. What was not verified.

Mention a lens only where its disagreement matters. Do not report lens by lens.

## Constraints

- **If no genuine emergent insight exists, say so.** Silence beats fabricated coherence.
- **If you are applying this mechanically**, name that and stop.
- **No false precision.** An honest range beats an ungrounded number; "I don't know" beats an
  ungrounded range.
- **Not everything survives propositional expression.** Name such a finding as tacit.

## Stop when

- The recommendation has survived its own strongest challenge.
- The question has dissolved into a more important one: say so, and recommend on that one.
- Progress needs an input that is not available: name it and stop.
