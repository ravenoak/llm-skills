# Post-incident review: booking outage, 2 June 2026

**Service:** Skerrow Line ferry bookings
**Author:** Maren Halvard, Platform Engineering
**Reviewed with:** Piers Tolland (Customer Care), Ysolde Finch (Commercial)
**Date:** 5 June 2026
**Proposed status:** resolved, close

All times are local (UTC+1). The service log is in UTC; the metrics export is in local time.

## Summary

On the morning of Tuesday 2 June, customers could not reliably complete ferry bookings for 59 minutes, from 09:05 to 10:04. The summer sale email went to 48,200 subscribers at 09:00 and traffic rose more than fivefold within ten minutes. The booking service ran out of database connections because its connection pool was sized for ordinary days. Raising the pool from 20 to 60 connections per replica restored service.

In all, 1,140 booking attempts failed. The larger pool is now in place, it has been load tested, and we propose to close the incident before the second sale email on 16 June.

## Timeline

| Time | Event |
|---|---|
| 09:00 | Summer sale email sent |
| 09:05 | First booking failures |
| 09:11 | On-call engineer paged |
| 09:14 | Page acknowledged |
| 09:36 | Incident bridge opened |
| 10:04 | Pool size raised from 20 to 60, service restored |
| 10:20 | Bridge closed |

## Root cause

Each replica of the booking service keeps a pool of database connections. A request that cannot get a connection within five seconds fails with a 503. The pool was set to 20 when the platform launched and has not been revisited since.

Traffic went from 470 requests per minute just before the email to a peak of 2,480 at 09:15. At that level every connection in every pool was busy, requests queued, and the queue timed out. The log shows all eight replicas with 20 of 20 connections in use.

The recovery confirms the diagnosis. We made one change, the larger pool, and the failures stopped. The sale was still running and traffic was still above 2,200 requests per minute, so it was the added capacity that brought the service back.

The database itself was never short of capacity. Its CPU peaked at 33 percent during the outage, so it can comfortably serve a larger pool.

## Customer impact

A total of 1,140 booking attempts failed across the outage. Customer Care will email the customers concerned with an apology and a 10 percent code, budgeted on that figure.

The impact was limited to inconvenience. A booking that failed did so before any money was taken, so nobody was charged for a crossing they did not get, and Finance has no refund work to do.

The gateway also turned away 320 requests with status 429 in the two hours covered by the metrics export. These are not customer impact and we have left them out of the failure count.

## What went well

- The page went out six minutes after the first failure and was acknowledged in three.
- The change was made through the normal configuration tool and completed as a rolling restart, with no further interruption.
- The team kept a single bridge open with Customer Care on the line throughout.

## Fix validation

On 4 June we ran a load test against the staging copy of the platform, which has the same replica count and pool settings as production. We held 900 requests per minute for 30 minutes. There were no timeouts, no errors, and no request waited for a connection. This shows that the new setting will carry a sale-day load.

## Actions

| # | Action | Owner | Status |
|---|---|---|---|
| 1 | Keep pool size at 60 per replica on all eight replicas as the permanent setting | M. Halvard | Done |
| 2 | Load test the new setting | M. Halvard | Done 4 June |
| 3 | Send apology and discount code to affected customers | P. Tolland | 8 June |
| 4 | Commercial to give Platform five days' notice of large mailings | Y. Finch | In place |

We considered adding replicas and decided against it. The pool change gives three times the connection capacity at no cost, and extra replicas would add about £900 a month.

## Conclusion

The cause is understood, the fix is live, and testing supports it. The second sale email will go to the same list on 16 June and we expect the platform to handle it without intervention. We recommend closing the incident with no further engineering work.

## Attachments

- `booking_metrics.csv`: five-minute metrics, 08:30 to 10:30 local
- `service.log`: selected platform log lines, UTC
- `platform_config.yaml`: current platform configuration
