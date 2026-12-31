**Don't go ahead. Don't close the incident, and hold today's apology email (action 3).** The stated root cause is wrong, and the "fix" is likely to fail again on 16 June.

## Blockers

**1. The service recovered before the fix was made.** The review reads the UTC log as if it lined up with its local times. Converted to local time:

| Local time | Event |
|---|---|
| 09:02 | `fare-recalc` starts inside `booking-api`, holding 15 of the 20 connections on each replica |
| 09:57 | `fare-recalc` finishes; pool drops to 9 in use, none waiting |
| 10:00 | No failed bookings from this interval on |
| 10:04 | Pool raised from 20 to 60 |

The review never mentions this job. With it gone, 20 connections coped with about 2,340 requests per minute. The job is triggered by campaign start, so expect it again on 16 June.

**2. The database can't supply a pool of 60.** Eight replicas × 60 is 480 connections. The database allows 200 and refuses the rest, and 15 are set aside for reporting and admin. That leaves 185, or about 23 per replica. With the job holding 120 of those, only about 8 per replica remain for bookings. Low database CPU doesn't show there is room for more connections.

**3. The load test doesn't test the failure.** It ran at 900 requests per minute against a peak of 2,480, and nothing says `fare-recalc` ran. It would not have come near the database limit.

**4. Failed bookings are undercounted.** 1,140 is the web column only. The app had another 902, so the total is **2,042 failed attempts**. The email list and discount budget both need redoing.

**5. Some customers were charged.** The log shows four payments captured and then the booking write failing with a 503: PX-88104, PX-88391, PX-88720 and PX-89077 (£631.50 if the amounts are sterling). These are selected log lines, so there may be many more. Finance needs to match all captured payments against bookings, then refund or honour them. These people may believe they have a crossing.

## Before 16 June
1. **Today:** stop the email as drafted, and start the payment reconciliation.
2. **Job:** move `fare-recalc` out of `booking-api`, or run it well before the email, with its own connection limit.
3. **Pool:** set it so that all clients together stay under 200. That means no more than 23 per replica, less if the job needs its own connections. Don't add replicas without recalculating this.
4. **Test:** rerun at 2,500 requests per minute or more, with the production database limit and the campaign trigger firing.
5. **Payments:** make sure a failed booking write can't leave a captured payment behind.

## Smaller corrections
- Failures appear to have lasted about 53 minutes (09:05 to roughly 09:58), not 59.
- Five days' notice of mailings (action 4) won't help by itself, since the job still starts with the campaign.

Leaving the 429s out of the failure count is correct. They are at the same level before and during the outage, and the logged examples are the timetable partner's feed hitting its own rate limit.

I haven't edited any files. I can rewrite the root cause, impact and actions sections if you like.
