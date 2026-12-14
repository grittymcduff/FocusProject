# Focus Mechanical Explorer v2.0

Interactive schematic of the 2016 Focus RS (default) and RS RX. Geometry is illustrative, not OEM CAD or a repair manual.

## Diagnostic workbench
- Six interactive animated circuits: vacuum/PCV/EVAP, intake, exhaust, oil, coolant and fuel. Click nodes to locate representative 3D components.
- Four-stroke inline-four animation with angle scrubbing and slow motion, idealized valve timing.
- Nine hypothetical fault profiles with adjustable load and severity; educational curves, not ECU predictions.
- Local CSV import, editable monitor mapping, trim units, RPM summaries and plots of trim, AFR/lambda, pressure and RPM. Synthetic example included. No logs uploaded.
- Symptom-based diagnostic checklist linked to the existing 3D model.

## Offline and hosting
Download the current index.html and open it directly in Chrome or Edge. All runtime code and styles are inline; no build step, remote dependencies or server. The original ZIP is a preserved v1 archive. Hosted Pages version caches after first visit, subject to browser storage availability. Reference links require internet.

## Limits
Road RS functional routing, placements and motion are schematic, not OEM verified. Do not use for torque, clearances, ordering or repair sequence. Fault curves are illustrative. RPM groups do not verify load, idle or closed-loop status. Confirm mapped units; compare lambda to lambda, AFR to AFR, and note equivalence ratio is inverse lambda. Combined trim is a multiplicative approximation. Avoid WOT with unresolved lean conditions.

## References
[COBB Focus RS tuning guide](https://cobbtuning.atlassian.net/wiki/spaces/PRS/pages/608632980/Focus%20RS%20Tuning%20Guide)

## GitHub Pages
Settings > Pages > Deploy from branch > main > /(root). Increment service worker cache version for releases.
