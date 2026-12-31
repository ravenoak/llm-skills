# On-call note: lockers failing to open, 3 November 2026

**Author:** Imre Vasko, platform on-call
**Written:** 11:10, Tuesday 3 November 2026
**Status:** open, customer-facing

## What is happening

Customers and couriers are reporting lockers that will not open. The app shows "Could not open locker, try again". A second or third try often works, so most parcels are still being collected, but support had 64 contacts by 10:30 against a normal morning of about 10.

## Timeline

- 06:30. Firmware 4.2 went to 180 lockers.
- Shortly after. Failed opens began. I was paged at 07:05 when the failed-open alert crossed its threshold.
- 07:20. Confirmed with support that the reports are real and spread across many sites.
- 08:15. Checked the unlock service. It is healthy: normal latency, no errors on our side, no deploys since last Thursday.
- 11:00. Pulled the open events for the morning (`data/events.csv`) and the fleet list (`data/lockers.csv`).

## Cause

The firmware update did it. The failures started right after the 06:30 push, and around 150 of the failing lockers are on 4.2. Lockers on 4.2 are failing at several times the rate of lockers on 4.1. Nothing else of ours changed this morning.

I have not found the fault in 4.2 itself. The release notes list the lock security fix, a new modem driver and changes to the retry timer. Any of the last two could be involved.

## Proposal

Roll the whole fleet's 4.2 lockers back to 4.1, starting tonight, using the rollback procedure in `runbook.md`.

- It takes two nights of work, because the procedure allows 90 lockers a night.
- It removes the lock security fix that 4.2 carries (advisory KL-SA-2026-07). Security have said they can accept that for a short period if we give them a date for re-release.
- Field engineering need to know by 16:00 today to staff tonight's window.

## Asks

- Approval for the rollback from the duty manager, Odalys Brennock.
- Support to keep the "try again" advice on the status page until the rollback is complete.
