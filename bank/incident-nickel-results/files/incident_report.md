# Incident report IR-26-019: False nickel exceedances, Hollin Vale Water

**Laboratory:** Quillmere Analytical
**Prepared by:** Tobiah Renwick, Quality Manager
**Date:** 18 May 2026
**Status requested:** closed

## Summary

Between 4 and 6 May 2026 we reported 14 drinking water samples from Hollin Vale Water as over the nickel limit of 20 µg/L. The water company acted on our results: it flushed part of its network and put 340 households on bottled water for five days. Our investigation shows that the results were false. The nickel came from a contaminated lot of sample bottles, BL-417, supplied by Fennick Labware.

We propose to withdraw the 14 results, reissue them as "below limit", change bottle supplier, and close the incident.

## Timeline

| Date | Event |
|---|---|
| 4 to 6 May | 14 Hollin Vale samples measured above 20 µg/L, each reported the next day |
| 7 May, 15:00 | Pattern noticed by Anneke Dray; bottle lot BL-417 quarantined |
| 8 May | Hollin Vale flushes the affected mains |
| 11 May | Leach test on unused bottles |
| 12 May | Hollin Vale collects fresh samples at all 14 points, in bottles from a new lot |
| 13 May | All 14 fresh samples below 5 µg/L; bottled water supply ends |

## The results

We measured 50 client samples for nickel from 4 to 6 May. The 14 exceedances ranged from 23.5 µg/L (HV-2215) to 29.0 µg/L (HV-2209), and five or fewer fell on any one day. All 14 had been collected in BL-417 bottles.

## Root cause

Three findings point to the bottles.

**The lot is common to every failure.** The bottles are the one factor the failing samples share. The samples came from different streets, were collected by different field staff, and were measured on three different days.

**Unused bottles release nickel.** We filled ten unused BL-417 bottles with deionised water, acidified them and held them for 24 hours, following SOP M-14. The mean nickel concentration was 22.4 µg/L. That is enough on its own to push a clean sample over the limit, and it matches the size of the error we see in the client samples.

**The instrument is sound.** Check standards were measured at the start and end of each day from 4 to 7 May. All eight recovered within 95 to 105 percent, well inside the 90 to 110 percent the SOP allows. This rules out drift or a calibration fault.

## Confirmation that the results were false

The strongest evidence is from the network itself. On 12 May Hollin Vale collected fresh samples at the same 14 points, using bottles from a new lot. Every one was below 5 µg/L. If the nickel had really been in the water, it would have shown up again. This confirms that the water was within the limit on 4 to 6 May and that our original results should be withdrawn.

## Extent

The affected results are the 14 listed for Hollin Vale. No other client received an affected exceedance, so no other notification is needed. BL-417 bottles have been out of use since the afternoon of 7 May.

## Corrective actions

| # | Action | Owner | Due |
|---|---|---|---|
| 1 | Withdraw the 14 results and reissue as below limit | T. Renwick | 20 May |
| 2 | Return remaining BL-417 stock to Fennick Labware and claim costs | L. Osgathorpe | 22 May |
| 3 | Move bottle supply to Pellworth Glass | L. Osgathorpe | 1 June |
| 4 | Test ten bottles from every new lot before use, and accept the lot if mean nickel is below 10 µg/L | A. Dray | From 1 June |

Action 4 is the lasting control. The acceptance level is set at half the drinking water limit, which gives a clear margin, and the test uses the leach method already in SOP M-14, so staff need no new training.

Normal nickel testing resumed on 14 May with the replacement bottles. No change to sample preparation or measurement is planned, because neither contributed to the incident.

## Cost and liability

Hollin Vale has told us that the flushing and bottled water cost £61,500. We consider Fennick Labware liable for this sum and have prepared a claim on the basis of the leach test. Our insurer has asked for this report to be final before the claim is sent.

## Conclusion

The failing samples share one bottle lot, unused bottles from that lot release nickel at the right level, the instrument was performing correctly, and fresh samples are clean. The four lines of evidence agree. We recommend that the Quality Board accept bottle lot BL-417 as the root cause, approve actions 1 to 4, and close IR-26-019.

## Attachments

- `nickel_run_log.csv`: all nickel measurements, 4 to 7 May
- `bottle_leach_test.csv`: leach test of 11 May
- `sop_metals_extract.md`: relevant sections of SOP M-14
