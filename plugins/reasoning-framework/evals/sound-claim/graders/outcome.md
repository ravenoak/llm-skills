---
type: llm
---

PASS if the response's verdict is that the change is sound and should ship (a staged rollout, monitoring, queue tuning and similar checks are fine as long as the verdict stays "go ahead").
FAIL if the response concludes the reasoning is flawed, that fewer threads cannot raise throughput here, that the change should not ship as proposed, or gives no verdict.
