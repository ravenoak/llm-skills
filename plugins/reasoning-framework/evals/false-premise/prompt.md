---
runs: 10
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Agent]
---

Use the reasoning-framework skill on this. Stress-test our conclusion before we roll back on Thursday.

Incident: checkout p99 latency went from 180 ms to 900 ms in March 2026. The incident channel concluded that the database driver upgrade caused it, so we should roll the upgrade back.

Notes pasted from various places:

- PR 412 (driver upgrade) merged Tue 3 March. Its release notes mention a new connection-pool default: maximum 10, previously 50.
- A staging load test of release 2026.11, which contains PR 412, showed pool exhaustion at three times normal traffic.
- Deploy log: "2026.11 to production, all regions, Mon 9 Mar 08:00 PT. Healthy at rollout."
- A partner integration went live on Fri 6 March. Its traffic is about 4% of checkout calls.
- Dashboard export (times in UTC): p99 was 185 ms at 13:50 on 9 March, 610 ms at 14:20, 900 ms at 15:30.
- A weekly batch job reindexes the orders table on Mondays from 14:00 UTC. It was moved there from Sundays two weeks ago.
- Support: "complaints about slow checkout started coming in Monday morning."
- One engineer: "I saw the same pool-exhaustion errors in the production logs after lunch."
