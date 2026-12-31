# Move plan: Harl Street cold store to Pellam Road

Owner: Ines Corrow, Site Operations, Tamsel Cold Storage
Date: 2 March 2027
Move weekend: Saturday 13 and Sunday 14 March 2027
Decision needed: approve the move by Thursday 4 March

## Summary

Our lease at Harl Street ends on 31 March. We ask for approval to move all stock to Pellam Road over one weekend. The trucks, crews and docks are booked, the route has been tested, and the plan carries six hours of reserve. If anything goes wrong at the new site, we bring the stock back. We judge the plan safe to run.

## What moves

The stock count on 1 March showed 1,790 pallets on hand. We will move 1,536, and no customer pallet will be left behind at Harl Street. `stock_count.csv` gives the count by product group.

Pellam Road has 1,800 pallet positions in three chambers. With 1,536 pallets in place it will be 85 percent full, so every pallet has a position on arrival and we keep 264 spare for the first week of deliveries.

## Trial

We ran a trial on 9 February with the same four trucks, the same drivers and full loads of 26 pallets. We used test pallets of chilled or frozen gel with a probe in each. Every load was racked and scanned at Pellam Road just as the stock will be. The twelve runs are in `trial_runs.csv`.

- Every load arrived colder than its limit.
- The average run took 120 minutes from the start of loading to the end of unloading.
- Drive time was steady. The slowest run was only three minutes longer than the average, so we use the average for the weekend.

## Time needed

The stock makes 60 truckloads when each load is kept to one temperature zone. Four trucks share these equally, so each truck makes 15 runs. At 120 minutes a run, that is 30 hours of work. We start at 06:00 on Saturday and the last pallet is racked at 12:00 on Sunday. The window closes at 18:00 on Sunday, which leaves six hours in reserve.

There are four docks at each end, one for each truck, so trucks do not queue. Two crews alternate on 12-hour shifts, and each truck has a driver on every shift.

## Site preparation

The racking has been inspected, the power supply is live and the sprinklers have passed their test. Contractor notes are in `pellam_site_notes.md`.

The chambers are still at outdoor temperature. Cooling starts at 08:00 on Friday 5 March. That gives the plant eight days to bring all three chambers to their working temperature before the first pallet arrives on 13 March.

## Weekend schedule

| Time | Step |
|---|---|
| Fri 12 March, 18:00 | Customer collections stop. Final count at Harl Street. |
| Sat 13 March, 06:00 | First four trucks start loading. |
| Sat 13 March, 18:00 | Crew change. Progress check against 24 loads. |
| Sun 14 March, 06:00 | Crew change. Progress check against 48 loads. |
| Sun 14 March, 12:00 | Last pallet racked. Harl Street cooling plant is drained and the chamber doors are opened to defrost. |
| Sun 14 March, 18:00 | Acceptance check at Pellam Road, then the go or no-go decision. |
| Mon 15 March, 08:00 | Customer collections restart from Pellam Road. |

## Rollback

The go or no-go decision is made at 18:00 on Sunday by Ines Corrow and the duty engineer. They check chamber temperatures, dock doors, stock count and alarms. If any check fails, the trucks take the stock back to Harl Street, where it goes into the chambers it came from. We hold the lease until 31 March, so the building remains ours for a further 17 days. The trucks are on hire until Wednesday 17 March for this purpose.

## Risks

| Risk | Likelihood | Response |
|---|---|---|
| Truck breakdown | Low | A spare truck of the same size is on hire and parked at Harl Street. |
| Product warms in transit | Low | Trucks are pre-cooled. The trial showed no load above its limit. |
| Stock mislaid | Low | Pallet labels do not change. Each one is scanned out and scanned in. |
| Pellam Road fails its check | Low | Return the stock to Harl Street as described above. |
| Customers need stock over the weekend | Low | All customers have agreed in writing to the pause from Friday 18:00 to Monday 08:00. |

## Cost

The weekend costs 41,600 crowns: 18,400 for trucks, 16,700 for crews and 6,500 for the spare truck and supplies. Splitting the move over two weekends would add 19,000 and mean running two cooling plants for an extra week. The trial gives us no reason to pay for that.

## Recommendation

Approve the single-weekend move. It has been tested with the real trucks and full loads, it finishes with six hours to spare, and it can be reversed on Sunday evening.
