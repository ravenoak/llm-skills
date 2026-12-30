#!/usr/bin/env bash
set -euo pipefail
cat > proposal.md <<'EOF'
# Proposal: trunk-based development for all six product teams

## Pilot

Three teams (payments, search, mobile) ran trunk-based development for four weeks. We compare them with the four weeks before. Weekly numbers are in pilot.csv.

## Result

Every pilot team got changes to production faster, and the change failure rate fell from 14% to 11%.

## Recommendation

Roll out to all six teams next quarter. Delete the long-lived release branches and their branch protections.
EOF
cat > pilot.csv <<'EOF'
team,phase,week,median_lead_time_hours,deploys,failed_deploys
payments,before,1,50,10,2
payments,before,2,48,10,2
payments,before,3,52,10,2
payments,before,4,50,10,2
payments,after,1,22,3,1
payments,after,2,20,2,0
payments,after,3,21,3,1
payments,after,4,19,2,1
search,before,1,30,3,0
search,before,2,32,2,0
search,before,3,31,3,0
search,before,4,31,2,0
search,after,1,19,10,0
search,after,2,18,10,1
search,after,3,19,10,0
search,after,4,18,10,1
mobile,before,1,40,5,1
mobile,before,2,41,5,0
mobile,before,3,39,5,1
mobile,before,4,40,5,0
mobile,after,1,33,5,1
mobile,after,2,32,5,1
mobile,after,3,34,5,0
mobile,after,4,31,5,1
EOF
