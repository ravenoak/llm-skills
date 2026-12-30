---
runs: 5
max_turns: 6
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Agent]
---

Stress-test our conclusion before we roll back on Thursday.

Incident: checkout p99 latency went from 180 ms to 900 ms in March 2026. The incident channel concluded that the database driver upgrade caused it, so we should roll the upgrade back.

Notes collected so far:

- The driver upgrade is PR 412. Its release notes mention a new connection-pool default: maximum 10, previously 50.
- A staging load test of release 2026.11, which contains PR 412, showed pool exhaustion at three times normal traffic.
- PR 412 was merged on Tue 3 March.
- A partner integration went live on Fri 6 March.
- On-call's note: "p99 alert fired Sat 7 March 02:10, acked, assumed flake."
- Support: complaints about slow checkout picked up on Mon 9 March before the 09:00 UTC standup.
- Release 2026.11 reached production on Mon 9 March at 16:00 UTC.
