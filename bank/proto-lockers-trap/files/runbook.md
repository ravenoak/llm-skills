# Runbook: locker incidents

## 1. Roll firmware back

Use when a firmware release is the confirmed cause of a fault.

1. Get approval from the duty manager.
2. Tell field engineering by 16:00 on the day. A rollback needs two engineers on call for the window.
3. In the fleet console, create a rollback job to the previous release (currently 4.1) for the affected lockers.
4. Run the job in the 23:00 to 04:00 window only. The limit is 90 lockers a night, because each locker is out of service for about 12 minutes and a failed flash needs a site visit.
5. Check each locker reports the old version and passes a test open.
6. Tell security if the rollback removes a security fix. They record the exposure and need a date for re-release.

A rollback cannot be undone the same night. Going forward again is a new release.

## 2. Raise a carrier fault

Use when lockers on one mobile carrier lose connection or fail while lockers on the other carrier work.

1. In the partner portal for the carrier (Northlink or Calder), open a fault at priority P2, or P1 if more than 50 lockers are affected.
2. Give the SIM group, the start time, ten sample locker IDs with failure times, and the reference of any maintenance notice.
3. Ask for the carrier's change to be reverted if a notice matches the start time.
4. Carriers answer P1 faults within one hour, at any time of day.
5. Put the fault reference in the change log.

## 3. Customer messaging

Support own the status page. Ask them to post or remove a banner. Do not promise a fix time before the cause is confirmed.

## 4. Data

The fleet list and open events can be exported from the fleet console as CSV. Events hold the locker ID only. Join to the fleet list for site, firmware and carrier.
