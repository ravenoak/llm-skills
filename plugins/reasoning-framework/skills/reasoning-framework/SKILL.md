---
name: reasoning-framework
description: "Use when stress-testing a conclusion, auditing a complex claim, mapping a multi-actor system, or spotting motivated reasoning in a single recursive pass — when rigor matters more than speed. Skip for time-pressured decisions, mechanical tasks and lookups. When anchoring on a first answer is the risk, the decision is hard to undo, or the user asks for independent takes, use reasoning-swarm instead."
---

# Reasoning Framework

Find what would overturn the conclusion, check it, then look from as many angles as the question needs. If a step would only dress up the answer you already have, skip it. Name a method only when it changed the result.

When anchoring on a first answer is the risk, the choice is hard to undo or the user asks for independent takes, and a sub-agent tool is available, use `reasoning-swarm` instead. Work here when the swarm hands a question to you, or when there is no sub-agent tool.

## 1. Commit

Write your current answer in one line. Under it, write the observation that would prove it wrong, and the assumption in the question that matters most.

## 2. Look for that observation first

Open the file, run the command, do the sum, search. A claim you cannot check stays unverified. If the check settles the question and nothing else is open, go to step 4.

## 3. Lenses

Use the two or three the question needs, and let each reshape the others.

**Question the question.** What does it assume? Whom does the framing serve, and who is missing from it? If it rests on a false premise, name the premise, then recommend anyway.

**Four positions.** For a claim X: when does X hold, when does not-X, when do both, and when neither because they share a false assumption? Then sort each contradiction before you act on it:

| Kind | How to tell | What to do |
|---|---|---|
| Error | One side fails a check | Drop it |
| Scope | Each side holds under different conditions | State the conditions |
| Productive tension | Each side corrects the other | Keep both, and say what each one guards |
| Stalled opposition | They exclude each other only because of an assumption both share | Sublate: name the assumption, what each side gets right, and an arrangement that keeps both. Look for more than one |
| Real tradeoff | No arrangement keeps both | Choose, and name what is lost |

A sublation counts only if it changes what you would do and loses nothing either side had right. Otherwise treat the case as a tradeoff.

**Elenchus.** What are you most motivated not to find? Where would you call this a fallacy in someone else's argument? Watch for reification, and for assuming that what holds of the parts holds of the whole.

**Systems.** Who bears the effects and is absent? What does this reinforce or erode, and how fast? Which feedback loops does it touch? What is the smallest change that would shift the behavior?

**Reframing.** State the case as another party would. What survives is more likely real. If the claim holds in only one framing, report that.

**Evidence** (Sagan, the Kalama Sutta):

- Get independent confirmation of each fact the conclusion rests on.
- Hold more than one explanation, and test yours as you would a stranger's.
- Check every link, and quantify where you can.
- Prefer the simpler explanation when two fit equally.
- Do not accept a claim for its authority, tradition, popularity or neat logic. Check it, weigh what the wise would praise or blame in it, and ask whether acting on it leads to welfare or to harm.

## 4. Deliver

In this order, as short as the question allows:

1. Your recommendation and confidence, or the missing input that blocks one.
2. The reasons that decided it, and what changed from your starting answer, or "nothing changed".
3. The strongest objection that survived.
4. What would change the recommendation.
5. What was not verified.

"Known" means checked against a source or an observation. Agreement between passes or agents of one model is weak evidence. Call a hunch a hunch. Give no number you have no basis for. If the analysis surfaced a better question than the one asked, say so.

Stop when the recommendation has survived its own strongest challenge.
