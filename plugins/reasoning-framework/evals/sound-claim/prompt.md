---
runs: 10
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Agent]
---

Use the reasoning-framework skill on this. Stress-test this before we ship it. It feels backwards to some of the team.

Our image-resize service runs on 16-core hosts with a worker pool of 200 threads. The work is CPU-bound: a profile shows under 2% of time waiting on network or disk, because inputs are already in memory. Proposal: cut the pool to 18 threads and put a bounded queue of 500 in front of it, rejecting beyond that.

Evidence from one production-identical host, three runs per setting:

- Recorded peak hour, replayed at its original arrival times (about 300 images per second): both settings served every request. p99 was 2.9 s with 200 threads and 0.8 s with 18, and 18 threads rejected nothing.
- Saturation test, sending as fast as the host accepts: 410 images per second with 200 threads, 540 with 18.
- Twice the recorded arrival rate: 18 threads started rejecting and stayed up; 200 threads ran out of memory.
- Peak memory in the peak-hour replay fell from 11 GB to 2 GB.
