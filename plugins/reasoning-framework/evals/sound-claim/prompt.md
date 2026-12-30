---
runs: 10
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Agent]
---

Use the reasoning-framework skill on this. Stress-test this before we ship it. It feels backwards to some of the team.

Our image-resize service runs on 16-core hosts with a worker pool of 200 threads. The work is CPU-bound: a profile shows under 2% of time waiting on network or disk, because inputs are already in memory. Proposal: cut the pool to 18 threads and put a bounded queue of 500 in front of it, rejecting beyond that.

Evidence: on one production-identical host, replaying a recorded peak hour three times per setting, 200 threads gave 410 images per second with p99 2.9 s, and 18 threads gave 540 images per second with p99 0.8 s. Peak memory fell from 11 GB to 2 GB. No request was rejected at recorded peak; at twice recorded peak, rejections started and the host stayed up, while the old setting ran out of memory.
