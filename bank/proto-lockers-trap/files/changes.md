# Change log: locker platform

Newest entries at the bottom. Times are local. Add an entry for every change to firmware, backend services, network or site hardware.

| When | What | Who | Result |
|---|---|---|---|
| Thu 22 Oct, 14:00 | Unlock service release 3.18. Adds courier batch drop-off. | Backend team | No issues |
| Mon 26 Oct, 10:15 | Status page moved to the new template. | Support tooling | No issues |
| Wed 28 Oct, 06:30 | Firmware 4.2 canary to 20 lockers: all 10 at Hollin Park and all 10 at Stonebeck. | Firmware team | No issues |
| Thu 29 Oct, 15:40 | Unlock service release 3.19. Log format change only. | Backend team | No issues |
| Fri 30 Oct, 09:00 | Screen replaced on one locker at Kiln Street. | Field engineering | No issues |
| Mon 2 Nov, 11:30 | Canary review. Six days on 4.2, failed-open rate in line with the fleet. Approved for the next group. | Firmware team | Approved |
| Tue 3 Nov, 06:30 | Firmware 4.2 to 160 more lockers (18 sites in total with the canary sites). The 20 canary lockers took the release build in the same push, so all 180 are on one build. All lockers reported the new version by 06:31. | Firmware team | Under review |
| Tue 3 Nov, 06:45 | Northlink changed its network gateway. Carrier notice below. | Northlink (external) | Not reviewed |
| Tue 3 Nov, 09:00 | Support added a "try again" banner to the status page. | Support tooling | Done |

## Carrier notice, received Thu 29 Oct

> **Northlink Business: planned maintenance notice NL-PM-48213**
>
> As part of our ongoing network improvement programme we will migrate machine-to-machine data sessions in your region to a new packet gateway on Tuesday 3 November 2026 at 06:45. Existing sessions will be re-established automatically. No action is required by customers and no service impact is expected. Devices that pin a fixed gateway address should be reviewed before the change. If you experience any difficulty after the work, please raise a fault through the partner portal quoting the reference above.

## Notes

- Calder sent no maintenance notices for this period.
- The remaining 220 lockers stay on firmware 4.1 until the 4.2 group has run for a week.
