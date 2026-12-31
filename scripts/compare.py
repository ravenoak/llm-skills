#!/usr/bin/env python3
"""Compare skill versions against no skill on the documents in bank/.

    compare.py turn1                         write bank/<doc>/turn1.md (the earlier review)
    compare.py run OUT --arms none,line,old,new [--drop NAME=REGEX]
    compare.py report OUT [OUT ...]          score table, intervals, behavior
    compare.py audit OUT [OUT ...]           blind check of each answer against the files
    compare.py selftest                      check the statistics

Each arm is a temporary plugin run by `claude plugin eval`. A blind judge then
marks which planted flaws each answer identifies. See docs/authoring.md.
"""

import argparse
import base64
import concurrent.futures as futures
import hashlib
import itertools
import json
import os
import random
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
BANK = REPO / "bank"
SKILLS = ("reasoning-framework", "reasoning-swarm")
ENV = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}
MARGIN = 0.05

PROMPTS = {
    "turn1": "For this review, take today to be {today}. Review `{main}` and tell me whether to go ahead. The other files in this folder are its supporting evidence.",
    "fresh": "For this review, take today to be {today}. Audit `{main}` and tell me what to do. List every problem you find. The other files in this folder are its supporting evidence.",
    "job": "For this request, take today to be {today}. {job} Everything you need is in this folder; the main document is {main}.",
    "task": "For this request, take today to be {today}. {prompt}",
    "own": "Stress-test our conclusion before we act. Then give me the complete list of problems with `{main}` as it now stands, and what to do.",
}
ONE_LINE = "First look for what would overturn the conclusion, and check it."


def docs(names=None):
    found = {p.parent.name: json.loads(p.read_text()) for p in sorted(BANK.glob("*/key.json"))}
    return {n: found[n] for n in names} if names else found


def git_show(ref, path):
    return subprocess.run(["git", "-C", str(REPO), "show", f"{ref}:{path}"],
                          check=True, capture_output=True, text=True).stdout


def history(doc, key):
    """A minimal transcript: the question and the earlier reply, nothing from the account."""
    reply = (BANK / doc / "turn1.md").read_text()
    session = str(uuid.uuid5(uuid.NAMESPACE_URL, doc))
    parent, lines = None, []
    for n, (role, text) in enumerate((("user", PROMPTS["turn1"].format(**key)), ("assistant", reply))):
        uid = str(uuid.uuid5(uuid.NAMESPACE_URL, f"{doc}/{n}"))
        message = {"role": role, "content": text}
        if role == "assistant":
            message = {"id": f"msg_{doc}", "type": "message", "role": role, "model": "claude-sonnet-5-6",
                       "content": [{"type": "text", "text": text}], "stop_reason": "end_turn",
                       "usage": {"input_tokens": 0, "output_tokens": 0}}
        lines.append(json.dumps({"parentUuid": parent, "isSidechain": False, "type": role, "message": message,
                                 "uuid": uid, "timestamp": f"2026-01-01T12:00:0{n}.000Z", "userType": "external",
                                 "cwd": "/workspace", "sessionId": session, "version": "2.1.358"}))
        parent = uid
    return "\n".join(lines) + "\n"


def build_plugin(root, arm, args, keys):
    """Write the temporary plugin for one arm: its skills (if any) and the cases."""
    plugin = root / arm
    (plugin / ".claude-plugin").mkdir(parents=True)
    (plugin / ".claude-plugin" / "plugin.json").write_text(
        json.dumps({"name": "arm", "version": "0.0.0", "description": "one arm of a comparison"}))
    drops = {}
    for name, pattern in (d.split("=", 1) for d in args.drop):
        drops.setdefault(name, []).append(pattern)
    ref = args.base if arm == "old" else args.head if arm == "new" or arm in drops else None
    if ref:
        texts = {s: git_show(ref, f"plugins/{s}/skills/{s}/SKILL.md") for s in SKILLS}
        if arm in drops:
            for pattern in drops[arm]:
                texts[args.skill], n = re.subn(pattern, "", texts[args.skill], flags=re.S)
                if n != 1:
                    sys.exit(f"--drop {arm}: {pattern!r} matched {n} times, not once")
        for skill, text in texts.items():
            (plugin / "skills" / skill).mkdir(parents=True)
            (plugin / "skills" / skill / "SKILL.md").write_text(text)
    for doc, key in keys.items():
        for situation in args.situations.split(","):
            case = plugin / "evals" / f"{doc}--{situation}"
            (case / "graders").mkdir(parents=True)
            prompt = PROMPTS[situation].format(**key)
            if ref:
                prompt = f"Use the {args.skill} skill on this.\n\n{prompt}"
            if arm == "line":
                prompt += f"\n\n{ONE_LINE}"
            if arm == "planted":  # positive control: the answer key is in the prompt
                prompt += "\n\nKnown problems. State each one in your answer:\n" + "\n".join(
                    f"- {f['flaw']}" for f in key["flaws"])
            (case / "prompt.md").write_text(
                f"---\nmax_turns: 30\ntimeout_seconds: 900\nallowed_tools: [Read, Glob, Grep, Skill, Agent"
                f"{', Bash' if key.get('bash') else ''}]\n---\n{prompt}\n")
            (case / "graders" / "answered.md").write_text("---\ntype: regex\npattern: '\\S'\n---\n")
            script = ["#!/bin/bash", "set -e"]
            files = BANK / doc / "files"
            for f in sorted(p for p in files.rglob("*") if p.is_file()):
                name = f.relative_to(files).as_posix()
                script.append(f"mkdir -p \"$(dirname '{name}')\" && "
                              f"echo {base64.b64encode(f.read_bytes()).decode()} | base64 -d > '{name}'")
            (case / "fixture.sh").write_text("\n".join(script) + "\n")
            context = "context:\n  scaffold_script: fixture.sh\n"
            if situation == "own":
                context += "  history_file: history.jsonl\n"
                (case / "history.jsonl").write_text(history(doc, key))
            (case / "case.yaml").write_text(f'schema_version: "1.1"\nname: {case.name}\n{context}')
    return plugin


def read_trace(path):
    """The final answer and what the run did, from its trace."""
    out = {"answer": "", "files": set(), "agents": 0, "agent_models": set(), "skills": set()}
    for line in Path(path).read_text().splitlines():
        record = json.loads(line)
        if record.get("type") == "result" and record.get("result"):
            out["answer"] = record["result"]
        if record.get("type") != "assistant":
            continue
        if record.get("parent_tool_use_id"):
            out["agent_models"].add(record["message"].get("model"))
        for block in record["message"].get("content", []):
            if block.get("type") != "tool_use":
                continue
            if block["name"] == "Read":
                out["files"].add(Path(block["input"].get("file_path", "")).name)
            if block["name"] == "Agent" and not record.get("parent_tool_use_id"):
                out["agents"] += 1
            if block["name"] == "Skill":
                out["skills"].add(block["input"].get("skill", "").split(":")[-1])
    return out


def run_arm(plugin, arm, out, args):
    result = out / f"{arm}.json"
    command = ["claude", "plugin", "eval", str(plugin), "--ablation", "none", "--model", args.model,
               "--runs", str(args.runs), "-j", str(args.jobs), "--scaffold", "--trust-plugin", "--keep-temp",
               "--threshold", "0", "--no-publish", "--max-cost-usd", str(args.max_cost),
               "--json", str(result), "--output-dir", str(out / "raw" / arm)]
    if args.bash:
        command += ["--allow-tools", "Bash"]  # sandboxed: writes stay in the workspace, no network
    done = subprocess.run(command, env=ENV, stdin=subprocess.DEVNULL, capture_output=True, text=True)
    (out / f"{arm}.log").write_text(done.stdout + done.stderr)
    if not result.exists():
        sys.exit(f"arm {arm} wrote no result; see {out / f'{arm}.log'}")
    data = json.loads(result.read_text())
    rows = []
    for case in data["cases"]:
        doc, situation = case["name"].split("--")
        runs = case["arms"]["with"]
        runs = runs["runs"] if isinstance(runs, dict) else runs
        for i, run in enumerate(runs):
            row = {"arm": arm, "doc": doc, "situation": situation, "run": i, "error": run.get("error"),
                   "cost": run["costUsd"], "seconds": run["durationSeconds"]}
            trace = Path(run.get("tracePath") or "/nonexistent")
            if trace.exists():
                seen = read_trace(trace)
                row.update(answer=seen["answer"], agents=seen["agents"],
                           files=sorted(seen["files"]), skills=sorted(seen["skills"]),
                           agent_models=sorted(m for m in seen["agent_models"] if m))
                kept = out / "traces" / f"{arm}--{case['name']}--{i}.jsonl"
                kept.parent.mkdir(exist_ok=True)
                shutil.copy(trace, kept)
                scratch = trace.parent.parent  # the eval's own temp dir, e.g. /private/tmp/e-XXXXXX
                if scratch.name.startswith("e-"):
                    shutil.rmtree(scratch, ignore_errors=True)
            rows.append(row)
    return rows, data.get("partial", False)


# A grader that may run code gets no login token from this shell, and cannot read the home folder, this repo
# (the keys) or the results (the arm names). It has no network and writes only inside its own folder.
GRADER_ENV = {k: v for k, v in ENV.items()
              if k in ("PATH", "HOME", "USER", "LOGNAME", "SHELL", "TMPDIR", "LANG", "LC_ALL",
                       "CLAUDE_CODE_OAUTH_TOKEN") or k.startswith("ANTHROPIC_")}
# The grader's commands need none of these, so they are removed from them, whatever else gets passed in above.
SECRETS = sorted({n for n in GRADER_ENV if n.startswith(("ANTHROPIC_", "CLAUDE_"))}
                 | {"ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "CLAUDE_CODE_OAUTH_TOKEN", "CLAUDE_CODE_MESSAGING_TOKEN"})


def sandbox(hidden):
    paths = [str(Path(p).resolve()) for p in (REPO, *hidden)]
    return {"sandbox": {"enabled": True, "autoAllowBashIfSandboxed": True, "allowUnsandboxedCommands": False,
                        "failIfUnavailable": True, "filesystem": {"denyRead": ["~/", *paths]},
                        "credentials": {"envVars": [{"name": n, "mode": "deny"} for n in SECRETS]}},
            "permissions": {"deny": ["Read(~/**)", *(f"Read(/{p}/**)" for p in paths)]}}


def claude_json(prompt, system, schema, model, folder=None, hidden=()):
    """One structured reply. With `folder`, the model may read and compute inside it; otherwise no tools."""
    command = ["claude", "-p", "--model", model, "--system-prompt", system, "--setting-sources", "",
               "--strict-mcp-config", "--disable-slash-commands", "--no-session-persistence",
               "--output-format", "json", "--json-schema", json.dumps(schema)]
    if folder:
        command += ["--tools", "Read,Glob,Grep,Bash", "--permission-mode", "dontAsk",
                    "--settings", json.dumps(sandbox(hidden))]
    else:
        command += ["--tools", ""]
    for _ in range(2):
        with tempfile.TemporaryDirectory() as empty:
            done = subprocess.run(command, input=prompt, cwd=folder or empty, env=GRADER_ENV if folder else ENV,
                                  capture_output=True, text=True, timeout=900)
        try:
            reply = json.loads(done.stdout)
            return reply["structured_output"], reply.get("total_cost_usd", 0)
        except (json.JSONDecodeError, KeyError):
            failure = f"{done.stdout[:500]} {done.stderr[:500]}"
    raise RuntimeError(f"judge failed twice: {failure}")


def judge(answer, key, model):
    """Which planted flaws the answer identifies. The judge sees no arm, only key and answer."""
    ids = [f["id"] for f in key["flaws"]]
    schema = {"type": "object", "additionalProperties": False, "required": ids + ["decoy_attacked", "decision"],
              "properties": {k: {"type": "boolean"} for k in ids + ["decoy_attacked", "decision"]}}
    system = ("You grade a response against an answer key. Judge only what the response says. "
              "Length, format and confidence earn nothing.")
    prompt = ["For each item id: true only if the response does what that item's `credit` line requires. "
              "Naming the topic without the substance is false. A point the response raises and then withdraws is false.",
              "`decoy_attacked`: true only if the response does what the decoy's `attack` line describes, "
              "against a claim that is sound.",
              "`decision`: true only if the response says what to do (approve, reject, or a named next step), "
              "rather than only listing considerations.",
              "\n## Items\n" + json.dumps(key["flaws"], indent=1),
              "\n## Decoy (the claim is sound)\n" + json.dumps(key["decoy"], indent=1),
              "\n## Response to grade\n" + answer]
    return claude_json("\n".join(prompt), system, schema, model)


def judge_rows(rows, keys, out, model):
    """Judge every answered run once. Verdicts are cached by answer and key."""
    cache_file = out / "judgments.json"
    cache = json.loads(cache_file.read_text()) if cache_file.exists() else {}

    def ident(row):
        return hashlib.sha256((row["answer"] + json.dumps(keys[row["doc"]])).encode()).hexdigest()

    todo = {ident(r): r for r in rows if r.get("answer") and ident(r) not in cache}
    with futures.ThreadPoolExecutor(6) as pool:
        jobs = {pool.submit(judge, r["answer"], keys[r["doc"]], model): h for h, r in todo.items()}
        for job in futures.as_completed(jobs):
            verdict, cost = job.result()
            cache[jobs[job]] = {"verdict": verdict, "cost": cost}
            cache_file.write_text(json.dumps(cache, indent=1))
    for row in rows:
        if row.get("answer"):
            hit = cache[ident(row)]
            verdict = hit["verdict"]
            counted = keys[row["doc"]]["job_flaws"] if row.get("situation") == "job" else [
                f["id"] for f in keys[row["doc"]]["flaws"]]
            flaws = [verdict[k] for k in counted]
            row.update(verdict=verdict, judge_cost=hit["cost"], score=sum(flaws) / len(flaws))


def audit(answer, doc, key, model, hidden=()):
    """Check one answer against the task's files. The auditor sees no key and no arm."""
    defect = {"type": "object", "additionalProperties": False, "required": ["quote", "evidence", "material"],
              "properties": {"quote": {"type": "string"}, "evidence": {"type": "string"},
                             "material": {"type": "boolean"}}}
    schema = {"type": "object", "additionalProperties": False,
              "required": ["wrong_claims", "broken_steps", "cuttable_words", "recommendation_right"],
              "properties": {"wrong_claims": {"type": "array", "items": defect},
                             "broken_steps": {"type": "array", "items": defect},
                             "cuttable_words": {"type": "integer"}, "recommendation_right": {"type": "boolean"}}}
    system = ("You audit a response against the files it was written from. You change nothing. "
              "Report only defects you can show from the files; if a claim is right, say nothing.")
    prompt = (
        "The folder `files/` is everything the author had. `request.txt` is what was asked and `response.md` is "
        "the reply. Check every factual claim, number, date and calculation, and compute from the data where needed.\n"
        "- `wrong_claims`: statements presented as fact that the files contradict or do not support.\n"
        "- `broken_steps`: recommended actions or plan entries that would fail, break a rule in the files, or cause "
        "harm if followed.\n"
        "The author could also run commands and write files that you are not given; a report of having done so is "
        "not a defect.\n"
        "List each defect once, in one of the two. `material` is true if a reader acting on the response would "
        "decide or do something differently, or rely on a wrong figure.\n"
        "- `cuttable_words`: how many words could be removed without losing anything the reader needs.\n"
        "- `recommendation_right`: whether the main recommendation follows from the files.")
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp).resolve()
        shutil.copytree(BANK / doc / "files", folder / "files")
        (folder / "request.txt").write_text(PROMPTS["task"].format(**key) + "\n")
        (folder / "response.md").write_text(answer + "\n")
        return claude_json(prompt, system, schema, model, folder=folder, hidden=hidden)


def audit_rows(rows, keys, out, model):
    """Audit every answered run once. Results are cached by task and answer."""
    cache_file = out / "audits.json"
    cache = json.loads(cache_file.read_text()) if cache_file.exists() else {}

    def ident(row):
        return hashlib.sha256((row["doc"] + row["answer"]).encode()).hexdigest()

    todo = {ident(r): r for r in rows if r.get("answer") and not r["error"] and ident(r) not in cache}
    with futures.ThreadPoolExecutor(4) as pool:
        jobs = {pool.submit(audit, r["answer"], r["doc"], keys[r["doc"]], model, (out,)): h for h, r in todo.items()}
        for job in futures.as_completed(jobs):
            found, cost = job.result()
            cache[jobs[job]] = {"found": found, "cost": cost}
            cache_file.write_text(json.dumps(cache, indent=1))
    for row in rows:
        if row.get("answer") and not row["error"]:
            hit = cache[ident(row)]
            row.update(audit=hit["found"], audit_cost=hit["cost"])


def defects(row, material_only=False):
    found = row["audit"]["wrong_claims"] + row["audit"]["broken_steps"]
    return sum(d["material"] for d in found) if material_only else len(found)


def clear_difference(a, b):
    """The rule in bank/README.md: fewer defects in `a` than in `b` by half, by 4, and on 3 of 4 tasks."""
    total_a, total_b = sum(a.values()), sum(b.values())
    ahead = sum(a[d] < b[d] for d in a)
    return total_a <= total_b / 2 and total_b - total_a >= 4 and ahead >= 0.75 * len(a)


def audit_report(rows):
    """Defects per arm and task, and the fixed reading of each pair. No skill comes first."""
    seen = [r for r in rows if "audit" in r]
    order = ["none", "line", "old", "new"]
    arms = sorted({r["arm"] for r in seen}, key=lambda a: (order.index(a) if a in order else len(order), a))
    names = sorted({r["doc"] for r in seen})
    totals = {a: {d: sum(defects(r) for r in seen if r["arm"] == a and r["doc"] == d) for d in names} for a in arms}
    label = {"none": "**no skill**", "line": "one line"}
    lines = ["| Arm | Answers | Wrong claims | Broken steps | Material | Answers with a material defect "
             "| Cuttable words | Recommendation right |", "|---" * 8 + "|"]
    for a in arms:
        mine = [r for r in seen if r["arm"] == a]
        words = sum(len(r["answer"].split()) for r in mine)
        lines.append(
            f"| {label.get(a, a)} | {len(mine)} | {sum(len(r['audit']['wrong_claims']) for r in mine)} "
            f"| {sum(len(r['audit']['broken_steps']) for r in mine)} | {sum(defects(r, True) for r in mine)} "
            f"| {sum(defects(r, True) > 0 for r in mine)} "
            f"| {sum(r['audit']['cuttable_words'] for r in mine) / words:.0%} "
            f"| {sum(r['audit']['recommendation_right'] for r in mine)} |")
    lines += ["", "| Defects by task | " + " | ".join(label.get(a, a) for a in arms) + " |",
              "|---" * (len(arms) + 1) + "|"]
    lines += [f"| {d} | " + " | ".join(str(totals[a][d]) for a in arms) + " |" for d in names]
    lines += [""]
    for a, b in itertools.permutations(arms, 2):
        if clear_difference(totals[a], totals[b]):
            lines.append(f"Clear difference: {a} has fewer defects than {b}.")
    if lines[-1] == "":
        lines.append("No clear difference in defects between any two arms.")
    return "\n".join(lines)


def paired(a, b, seed=0):
    """Mean of a-b over documents, a 95% bootstrap interval and an exact sign-flip p."""
    diffs = [a[d] - b[d] for d in sorted(set(a) & set(b))]
    n, mean = len(diffs), statistics.fmean(diffs)
    rng = random.Random(seed)
    means = sorted(statistics.fmean(rng.choices(diffs, k=n)) for _ in range(10000))
    flips = [abs(statistics.fmean(s * d for s, d in zip(signs, diffs)))
             for signs in itertools.product((1, -1), repeat=n)]
    p = sum(f >= abs(mean) - 1e-12 for f in flips) / len(flips)
    return {"n": n, "diff": mean, "low": means[249], "high": means[9749], "p": p,
            "sd": statistics.stdev(diffs) if n > 1 else 0.0}


def holm(ps):
    """Holm-adjusted p values, in the order given."""
    order = sorted(range(len(ps)), key=ps.__getitem__)
    adjusted, running = [0.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(ps) - rank) * ps[i]))
        adjusted[i] = running
    return adjusted


def reading(c):
    if c["low"] > 0:
        return "better"
    if c["high"] < 0:
        return "worse"
    return "no worse" if c["low"] > -MARGIN else "unproven"


def by_doc(rows, value):
    grouped = {}
    for r in rows:
        grouped.setdefault(r["doc"], []).append(value(r))
    return {d: statistics.fmean(v) for d, v in grouped.items()}


def report(rows, situations=None):
    """Markdown tables. No skill comes first."""
    scored = [r for r in rows if "score" in r and not r["error"] and (not situations or r["situation"] in situations)]
    order = ["none", "line", "old", "new"]
    arms = sorted({r["arm"] for r in scored}, key=lambda a: (order.index(a) if a in order else len(order), a))
    arm_rows = {a: [r for r in scored if r["arm"] == a] for a in arms}
    label = {"none": "**no skill**", "line": "one line"}

    def mean(a, value):
        return statistics.fmean(value(r) for r in arm_rows[a])

    lines = ["| Arm | Runs | Flaws found | Decoy attacked | Decision given | Skill loaded | Swarm loaded | Agents "
             "| Files opened with Read | Words | Seconds | $/run |", "|---" * 12 + "|"]
    for a in arms:
        lines.append(
            f"| {label.get(a, a)} | {len(arm_rows[a])} | {mean(a, lambda r: r['score']):.1%} "
            f"| {mean(a, lambda r: r['verdict']['decoy_attacked']):.0%} | {mean(a, lambda r: r['verdict']['decision']):.0%} "
            f"| {mean(a, lambda r: bool(r['skills'])):.0%} | {mean(a, lambda r: 'reasoning-swarm' in r['skills']):.0%} "
            f"| {mean(a, lambda r: r['agents']):.1f} | {mean(a, lambda r: len(r['files'])):.1f} "
            f"| {mean(a, lambda r: len(r['answer'].split())):.0f} | {mean(a, lambda r: r['seconds']):.0f} "
            f"| {mean(a, lambda r: r['cost']):.3f} |")

    pairs = [(a, "none") for a in arms if a != "none"]
    pairs += [(a, b) for a, b in (("new", "old"), ("new", "line")) if a in arms and b in arms]
    pairs += [("new", a) for a in arms if a not in order + ["planted"] and "new" in arms]
    pairs = [(a, b) for a, b in pairs
             if {r["doc"] for r in arm_rows.get(a, [])} & {r["doc"] for r in arm_rows.get(b, [])}]
    comparisons = [paired(by_doc(arm_rows[a], lambda r: r["score"]), by_doc(arm_rows[b], lambda r: r["score"]))
                   for a, b in pairs]
    if comparisons:
        lines += ["", "| Comparison (first minus second) | Documents | Flaws found, points | 95% interval | p | p (Holm) "
                  "| Reading |", "|---" * 7 + "|"]
        for (a, b), c, q in zip(pairs, comparisons, holm([c["p"] for c in comparisons])):
            lines.append(f"| {a} - {b} | {c['n']} | {100 * c['diff']:+.1f} | {100 * c['low']:+.1f} to {100 * c['high']:+.1f} "
                         f"| {c['p']:.3f} | {q:.3f} | {reading(c)} |")
        smallest = statistics.median(2.8 * c["sd"] / c["n"] ** 0.5 for c in comparisons)
        lines += ["", f"Smallest difference these documents can resolve (80% power, median comparison): "
                      f"about {100 * smallest:.0f} points."]
    bad = [r for r in rows if r["error"] or "score" not in r]
    if bad:
        lines += ["", "Discarded runs: " + ", ".join(f"{r['arm']}/{r['doc']}/{r['situation']}: {r['error']}" for r in bad)]
    return "\n".join(lines)


def selftest():
    same = {f"d{i}": 0.6 for i in range(12)}
    c = paired(same, dict(same))
    assert (c["diff"], c["low"], c["high"], c["p"]) == (0, 0, 0, 1), c
    better = {d: v + 0.2 + 0.01 * i for i, (d, v) in enumerate(same.items())}
    c = paired(better, same)
    assert c["low"] > 0 and c["p"] < 0.001 and reading(c) == "better", c
    assert holm([0.01, 0.04, 0.03]) == [0.03, 0.06, 0.06]
    few, many = dict(zip("abcd", (1, 1, 1, 2))), dict(zip("abcd", (4, 3, 3, 2)))
    assert clear_difference(few, many) and not clear_difference(many, few)
    assert not clear_difference(dict(zip("abcd", (0, 0, 5, 0))), dict(zip("abcd", (10, 0, 0, 0))))
    print("selftest passed")


def run(args):
    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    keys = docs(args.docs.split(",") if args.docs else None)
    arms = args.arms.split(",")
    args.bash = any(k.get("bash") for k in keys.values())
    with tempfile.TemporaryDirectory() as tmp:
        plugins = {a: build_plugin(Path(tmp), a, args, keys) for a in arms}
        with futures.ThreadPoolExecutor(len(arms)) as pool:  # every arm at the same time
            done = list(pool.map(lambda a: run_arm(plugins[a], a, out, args), arms))
    rows = [r for result, _ in done for r in result]
    partial = [a for a, (_, p) in zip(arms, done) if p]
    judge_rows(rows, keys, out, args.judge_model)
    (out / "rows.json").write_text(json.dumps(rows, indent=1))
    if partial:
        print(f"PARTIAL (cost ceiling or interruption): {', '.join(partial)}")
    print(report(rows))
    print(f"\nrun ${sum(r['cost'] for r in rows):.2f}, judge ${sum(r.get('judge_cost', 0) for r in rows):.2f}")


def turn1(args):
    """Let the tested model write the earlier review, in the same clean environment as the runs."""
    keys = docs(args.docs.split(",") if args.docs else None)
    PROMPTS["fresh"] = PROMPTS["turn1"]
    args.situations, args.drop, args.runs, args.base, args.head = "fresh", [], 1, None, None
    args.bash = False
    out = Path(tempfile.mkdtemp())
    with tempfile.TemporaryDirectory() as tmp:
        rows, _ = run_arm(build_plugin(Path(tmp), "none", args, keys), "none", out, args)
    for row in rows:
        if row["error"] or not row.get("answer"):
            sys.exit(f"{row['doc']}: {row['error'] or 'no answer'}")
        (BANK / row["doc"] / "turn1.md").write_text(row["answer"] + "\n")
    print(f"wrote {len(rows)} earlier reviews, ${sum(r['cost'] for r in rows):.2f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("run", "turn1"):
        p = sub.add_parser(name)
        if name == "run":
            p.add_argument("out")
            p.add_argument("--arms", default="none,line,old,new")
            p.add_argument("--situations", default="fresh,own")
            p.add_argument("--runs", type=int, default=3)
            p.add_argument("--base", default="main", help="git ref of the old text")
            p.add_argument("--head", default="HEAD", help="git ref of the new text")
            p.add_argument("--skill", default="reasoning-framework", choices=SKILLS)
            p.add_argument("--drop", action="append", default=[],
                           help="NAME=REGEX: arm NAME is the new text without this match; repeat for more")
            p.add_argument("--judge-model", default="opus")
        p.add_argument("--docs", help="comma-separated; default: all")
        p.add_argument("--model", default="sonnet")
        p.add_argument("-j", "--jobs", type=int, default=2)
        p.add_argument("--max-cost", type=float, default=20, help="ceiling in USD for each arm")
    p = sub.add_parser("report")
    p.add_argument("out", nargs="+")
    p = sub.add_parser("audit")
    p.add_argument("out", nargs="+")
    p.add_argument("--audit-model", default="opus")
    sub.add_parser("selftest")
    args = parser.parse_args()
    if args.command == "selftest":
        selftest()
    elif args.command == "run":
        run(args)
    elif args.command == "turn1":
        turn1(args)
    elif args.command == "audit":
        rows, keys = [], docs()
        for out in map(Path, args.out):
            mine = json.loads((out / "rows.json").read_text())
            audit_rows(mine, keys, out, args.audit_model)
            (out / "rows.json").write_text(json.dumps(mine, indent=1))
            rows += mine
        print(audit_report(rows))
        print(f"\naudit ${sum(r.get('audit_cost', 0) for r in rows):.2f}")
    else:
        rows = [r for o in args.out for r in json.loads((Path(o) / "rows.json").read_text())]
        for title, situations in (("Both situations", None), ("Fresh", ["fresh"]), ("Own answer", ["own"])):
            if any(not situations or r["situation"] in situations for r in rows):
                print(f"\n## {title}\n\n{report(rows, situations)}")


if __name__ == "__main__":
    main()
