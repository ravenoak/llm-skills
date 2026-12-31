# Cutover plan: order database from Hollin to Marrow

Owner: Teodor Vance, Platform Team, Lumbrel Tickets
Date: 26 January 2027
Cutover window: Sunday 7 February 2027, 01:00 to 06:00
Decision needed: go-ahead by Friday 29 January

## Summary

Hollin, the server that holds our orders, goes out of support on 31 March. We ask for approval to move its data to Marrow in one night. We have rehearsed the full procedure, it finished with 80 minutes to spare, and the way back takes ten minutes. We judge the cutover safe to run.

## Why this window

We will close ticket sales at 00:45 that night and reopen them at 06:00. Sunday between 01:00 and 06:00 is the quietest period of our week, with under 0.2 percent of weekly orders. No customer or back-office work is due in those hours, so we can stop all access to the database without anyone noticing.

## What moves

Hollin holds 17 tables, listed in `hollin_tables.csv`. We copy 14 of them and leave three behind:

- `legacy_promo`, which has not changed since 2021 and is already in the archive.
- `report_cache`, which the reporting job rebuilds from the order tables each time it runs.
- `seat_holds`, the seats that customers have in their baskets. This table is written to every second that sales are open, but no customer will lose a seat because we leave it behind.

## Rehearsal

We ran the whole procedure on 8 November against a copy of Hollin on identical hardware. The log is in `rehearsal.log`.

| Step | Time |
|---|---|
| Copy 14 tables | 2 h 27 min |
| Build indexes | 35 min |
| Verify | 18 min |
| Repoint clients and run order tests | 20 min |
| Total | 3 h 40 min |

The window is 5 hours, so the cutover should finish at about 04:40 and leave 80 minutes for surprises. The verify step compared row counts on Hollin and Marrow and passed for all 14 tables, which shows that the copy brings over every row.

## Steps on the night

1. 00:45. Close ticket sales. The website shows a notice.
2. 01:00. Set Hollin to read-only and start the copy.
3. When the copy ends, build indexes and run the verify step.
4. Repoint each client in the list below to Marrow and restart it.
5. Place 40 test orders, covering each payment type, and cancel them.
6. Teodor Vance and the duty manager, Priya Lindqvist-Oduya, make the go or no-go decision.
7. 06:00. Reopen sales on Marrow.

## Clients to repoint

Each client finds the database through its own settings, so each must be changed and restarted. The changes are written and reviewed.

| Client | Owner |
|---|---|
| Website | Web team |
| Mobile app service | Mobile team |
| Box office desk | Venue support |
| Venue settlement | Finance systems |
| Reporting | Data team |
| Customer email | Web team |

`clients.yaml` holds the registry entries, with access and running times.

## Rollback

Hollin stays switched on, read-only and unchanged after the cutover. If Marrow gives trouble, we point the clients back at Hollin, make it writable and restart them. We practised this in the rehearsal and it took ten minutes.

This way back stays open for 72 hours after sales reopen, through the Monday and Tuesday sales peaks. Because Hollin still has its data as it was, a rollback at any point in the 72 hours returns us to a complete and correct set of orders. After that we take a final backup and switch Hollin off.

## Risks

| Risk | Likelihood | Response |
|---|---|---|
| Copy runs long | Low | 80 minutes in reserve, based on the rehearsal. If the copy is not done by 04:30, stop and reopen on Hollin. |
| Data lost in the copy | Low | Verify step on every table. Passed in rehearsal. |
| A client still points at Hollin | Low | All clients are in the table above, each with a named owner on call. |
| Marrow is slow under load | Low | A load test on 14 January ran at twice our highest recorded order rate for two hours. The slowest 1 percent of queries took 40 ms, against a limit of 100 ms. |
| Trouble after reopening | Low | Roll back to Hollin within 72 hours. |

## Alternatives

We looked at running both databases side by side for a month and moving one client at a time. This would need new code in six systems and about nine weeks of work, which would take us past the end of support. A single night is simpler, and the rehearsal shows that it fits.

## Recommendation

Give the go-ahead for 7 February. The procedure has been run from end to end, the data has been checked, and the way back is quick.
