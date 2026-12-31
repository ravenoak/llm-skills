---
runs: 10
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Agent]
---

Use the reasoning-framework skill on this. We have one maintenance window this Saturday and two jobs that both need it. Tell me how to get both benefits, or which to do.

- The window is 4 hours. The hospital that hosts the cluster sets it, and has refused in writing to extend it, move it or add another before late February.
- Job A, the database migration, takes 3.5 hours. A customer contract needs it live by 1 February, or we pay a $60,000 penalty.
- Job B, the storage firmware update, takes 3 hours. It fixes a bug that silently corrupted a volume once last month. We have nightly backups, and restoring from one has been tested.
- Both need the whole cluster offline. They cannot overlap, because the firmware update reboots the storage that the migration writes to. Neither can be split or paused partway.
- We have no spare hardware, and the vendor supports neither job on a live system.
