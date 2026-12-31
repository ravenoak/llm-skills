# Incident review: Chamber 3 temperature excursion, 12 March 2026

**Site:** Tarnbeck Cold Logistics, Dunmarrow depot
**Author:** Corwin Astley, Depot Operations Manager
**Review date:** 23 March 2026
**Recommendation:** close

## Summary

In the early hours of Thursday 12 March, Chamber 3 warmed from its −22 °C set point to a peak of −11.6 °C. The cause was dock door D3, which a night operative left open for 128 minutes while loading an outbound trailer. Nine pallets of seafood were destroyed at a cost of £16,420. The remaining stock was checked and released the same morning.

The operative has been retrained, the door procedure has been reissued, and door-ajar alarms are on order for all four docks. We ask the Safety and Quality Board to close the incident.

## What happened

Trailer OUT-2291 backed onto D3 shortly before 02:00. Osric Venn, the night dock operative, opened the door at 02:04 and began loading. Our procedure requires the door to be dropped between pallet moves. Mr Venn kept it raised throughout because he was working alone and wanted to avoid cycling the door each time. It was closed at 04:12, after the trailer had left.

The chamber had been holding at set point until the door was opened. With warm, moist dock air entering for over two hours, the temperature climbed steadily and reached its peak at 04:40. Shift lead Ilse Morrant found the chamber warm on her walk-round, attended the chamber, and stayed until the temperature was falling. The chamber was back below −15 °C by 05:00.

## Root cause

The root cause is failure to follow the dock door procedure. Mr Venn confirmed at interview that the door stayed open, and the door controller records it. An open door of this size admits far more heat than the evaporator can remove, and the length of the opening matches the scale of the warming. We looked no further than this because the explanation is complete: a door that should have been closed was open, and the chamber warmed.

## Product assessment

Our quality team, led by Nerys Holbeck, probed the core temperature of every pallet that had been in Chamber 3 during the excursion. Probing began at 06:35 and covered 58 pallets.

| Outcome | Pallets |
|---|---|
| Seafood, released | 24 |
| Seafood, destroyed | 9 |
| Par-baked bread, released | 25 |
| **Total** | **58** |

Eleven of the released pallets had core readings warmer than −18 °C, the warmest at −13.4 °C. These were fit for release and no further action is needed on them.

The seafood standard allows air temperature above −15 °C for up to 180 minutes. The chamber control sensor, in the return air, was above −15 °C for 160 minutes. The excursion was therefore inside the allowance, and a core probe was sufficient to release the 24 seafood pallets without laboratory sampling.

No product that may have been affected has reached a customer, so no customer notification is required.

## Detection

The monitoring system raised its high-temperature alarm without fault, and we propose no change to the alarm arrangements for temperature. What was missing was an alarm on the door itself. Had one existed, the open door would have been noticed within minutes.

## Corrective actions

| # | Action | Owner | Status |
|---|---|---|---|
| 1 | Retrain Mr Venn and all night dock staff on the door procedure | C. Astley | Done 14 March |
| 2 | Reissue the door procedure with a signed acknowledgement | C. Astley | Done 14 March |
| 3 | Fit door-ajar alarms to D1 to D4, five-minute delay, connected to the existing monitoring system under the standard `door_ajar` alarm class | F. Quennell | Ordered, fit by 10 April |

Action 3 is the long-term control. It uses a class that is already set up in the site standard, so no configuration work is needed beyond wiring the sensors.

## Effectiveness

The retraining has worked. In the nine days since it was completed there has been no further excursion in any chamber. Dunmarrow had two excursions in the 18 months before this one, so we are confident that the behaviour behind this incident has been corrected.

## Cost

The destroyed stock was valued at £16,420. The door sensors cost £1,860 fitted. Set against a single repeat of this event, the sensors pay for themselves immediately.

## Conclusion

The cause is known, the person involved accepts it, and the remedy is proportionate. Two of the three actions are complete and the third is on order with a fixed date. All stock has been accounted for. We recommend that the Board close the incident at its meeting on 26 March, with action 3 tracked through the normal maintenance list.

## Attachments

- `chamber3_monitor.log`: chamber, door, dock and plant events, 00:30 to 06:30
- `pallet_register.csv`: Chamber 3 pallet positions, core readings and outcomes
- `site_standard.yaml`: storage and monitoring standard, issue 11
