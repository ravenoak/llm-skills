**Don't approve the 7 February cutover.** The plan doesn't fit its window, its rollback would lose orders, and its own rehearsal log shows missing rows. There is still time to fix it before support ends on 31 March.

## Blockers

**1. The copy won't finish in time.** `scan_events` was 23 GB at the rehearsal and was 326 GB on 25 January. The 14 tables have gone from 441 GB to 780 GB.

| Step | Rehearsal | At 25 January sizes |
|---|---|---|
| Copy ends (3.0 GB/min) | 03:27 | **05:20** |
| All steps end, later steps not scaled up | 04:40 | **06:33** |
| All steps end, later steps scaled with size | 04:40 | **about 07:14** |

The table will probably be bigger still by 7 February. Your 04:30 stop rule would abort the night. The limit is source disk read, so adding copy streams is unlikely to help.

**2. Rollback loses every change made after reopening.** Hollin stays as it was at 01:00 on Sunday, so orders, payments, refunds and scans made after 06:00 exist only on Marrow. Pointing clients back would leave customers who have paid with no record of their order, potentially across 72 hours that include both sales peaks. The ten-minute practice had no new data to carry back.

**3. The rehearsal lost 527 orders and still passed.** The log shows 48,211,904 rows in `orders` on Hollin and 48,211,377 on Marrow. The check allows a 0.01% difference, so it reported PASS. The source was read-only with no clients connected, so live traffic doesn't explain the gap.

**4. The gate scanner hub is missing from the client list.** It is in `clients.yaml` but would still point at Hollin. It couldn't record entries there, wouldn't see tickets sold after the cutover, and would lose its database when Hollin is switched off. People could be held up or turned away at venue doors.

**5. Venue settlement runs during the window.** It starts Sunday at 03:00, needs write access, and must get its file to the bank by 05:00. With Hollin read-only from 01:00, venues would be paid a week late.

## Before asking again

- **Missing rows:** find the cause, require exact counts, and add content checks such as per-table checksums.
- **Copy time:** if `scan_events` rows never change after they're written, copy the history beforehand and only the newest rows on the night. I haven't confirmed that they don't.
- **Rollback:** either replicate Marrow's changes back to Hollin, or write and rehearse a way to replay them. Otherwise, state that reopening is the point of no return.
- **Clients:** add the scanner hub, and check live connections on Hollin for any others.
- **Settlement:** agree with Finance systems how to run it before 01:00, or choose another arrangement that meets the bank deadline.
- **Rehearsal:** repeat it at current size with all seven clients and a rollback after new orders. Set the stop time from those results.

## What holds up
- **Tables left behind:** leaving out `seat_holds` is safe, since the last holds expire by 00:55. The reasons for `report_cache` and `legacy_promo` are consistent with the table list. Do check that Marrow has an empty `seat_holds` table, and `report_cache` too, for the clients that use them.
- **Load test:** the reported 40 ms against a 100 ms limit is fine. I only have the plan's summary of it.

Sundays from 14 February to 28 March remain. I'd aim for late February or early March, leaving at least one spare date. I can draft the revised plan sections or a note to Teodor Vance if that helps.
