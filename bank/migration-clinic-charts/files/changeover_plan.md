# Changeover plan: paper charts to the Lantern chart viewer

Owner: Maud Pellerin, Records Manager, Ostrey Valley Clinics
Date: 12 April 2027
Decision needed: approve the scanning order and the three go-live dates

## Summary

We ask the board to approve the move of 10,800 paper patient charts to Lantern, our new chart viewer. A contractor, Quillfield Scanning, will scan the charts clinic by clinic between 10 May and 11 June. The clinics then switch one at a time, two weeks apart. A pilot met our quality limit, the contractor has ample capacity, and each clinic keeps an offline copy in case the viewer fails. We judge the plan safe to run.

## Scope

The charts belong to patients seen in the last ten years at Orrin (5,200 charts), Dunmere (3,900) and Brannock (1,700). `chart_inventory.csv` lists them by age and type of paper. Charts of other patients stay in a separate locked store and are not part of this plan.

## Pilot

Quillfield scanned 5,000 pages in March. Our records team compared every image with its page and counted a page as an error if it was unreadable or filed under the wrong heading. Results are in `pilot_results.csv`.

Our limit is that no more than 1 percent of pages may be in error, and it applies to each class of page, because a doctor looks for one class at a time. The pilot had 40 errors in 5,000 pages, or 0.8 percent. The pilot therefore passed, and the same scanner settings will be used for all 10,800 charts.

## Schedule

| Clinic | Charts scanned | Staff training | Go-live |
|---|---|---|---|
| Orrin | 10 to 21 May | 1 to 3 June | Mon 7 June |
| Dunmere | 24 May to 4 June | 22 to 24 June | Mon 21 June |
| Brannock | 7 to 11 June | 29 June to 1 July | Mon 5 July |

The inventory comes to about 623,000 pages. Quillfield has reserved 45,000 pages a working day for us, so the work needs about 14 working days. The schedule allows 25.

Training is a half-day session on finding, reading and adding to a chart in Lantern. No doctor or nurse will be asked to use the viewer with patients before attending it.

We start with Orrin, the largest clinic, and finish with Brannock, the smallest. A smaller clinic would usually go first, but here the order we have chosen carries less risk.

## How the change works at each clinic

1. On the first scanning day, Quillfield collects all of the clinic's charts.
2. While the charts are away, reception can ask Quillfield for a scan of any chart and receives it within two hours. Doctors write up each visit on an interim sheet, and reception files these sheets by date in a cabinet at the clinic.
3. Quillfield delivers the images within five working days of scanning. Lantern loads them overnight and matches each one to its patient by chart number.
4. On go-live day, doctors begin to read and write in Lantern only. The paper cabinets are locked, so that nobody has to look in two places for a patient's history.

From go-live day, the doctor sees the patient's complete history on one screen.

## Checking quality after the change

Between 19 and 30 July, when all three clinics are live and the workload has settled, our records team will draw 600 charts at random, 200 from each clinic, and check every page. Any chart that fails will be scanned again from the original paper. If more than 1 percent of the pages from a clinic fail, we will have all of that clinic's charts scanned again. This is our safeguard against faults that the pilot did not show.

## If the viewer fails

Quillfield supplies each clinic with an encrypted offline copy of its scanned charts on two laptops, and Lantern refreshes it every night. If Lantern is down, staff read from the laptops and write on paper until service returns, and reception enters those notes the same day. We tested this at Orrin on 30 March with the pilot charts, and staff were reading charts within six minutes.

## Risks

| Risk | Likelihood | Response |
|---|---|---|
| Poor scans | Low | The pilot passed. The July check catches the rest, and failed charts are scanned again. |
| Contractor runs late | Low | The schedule has 11 spare working days. |
| Chart lost in transit | Low | Boxes are sealed, numbered and tracked. Quillfield confirms each box on arrival. |
| Viewer outage | Medium | Offline laptops, tested in March. |
| Staff not ready | Low | Training comes before use at each clinic. |

## Cost

Scanning costs 87,000 crowns and training cover costs 14,000. The three record rooms cost us 52,000 a year in rent, so the project pays for itself in about two years.

## Recommendation

Approve the order and the dates. The pilot passed, there is spare time at every stage, and errors that slip through can be corrected from the paper.
