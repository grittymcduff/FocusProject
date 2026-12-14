# Focus Mechanical Explorer v4.0.1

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

## V3 workshop
Open **Workshop V3** in the header. Includes the reference-led RS crankcase assembly (catalog-listed separator, gasket, sensor-equipped tube, eight listed fasteners), additional schematic balance shafts, browser-local case records with JSON backup/import, generic J1962 CAN socket reference, KOEO absolute pressure comparator, two-log analysis with manual channel mapping and optional temperature/closed-loop filters, linked sample cursor, and conceptual feedback chain. Case records and log contents stay local; demo logs are fictional. No VIN-specific wiring assignments, OEM dimensions, service limits, or repair procedures have been invented. Browser storage can be cleared; export case JSON regularly. Comparison uses sample means and candidate operating groups, not confirmed operating states.

References: [RS crankcase catalog](https://www.fordpartsgiant.com/parts-list/2016-ford-focus-all_wheel_drive_rs/engine/emission_control_crankcase.html), [Ford RS technical training](https://www.manualslib.com/manual/1255898/Ford-Focus-Rs-2016.html), [COBB monitor definitions](https://cobbtuning.atlassian.net/wiki/spaces/PRS/pages/96996998/Engine%20Transmission%20Monitor%20List%20for%20Ford%20Vehicles), [standard J1962 pin functions](https://circuitlens.app/pinouts/obd-ii-diagnostic-connector-sae-j1962-16-pin).


## V4 graphics engine
An independent noncommercial hobby project, not affiliated with or endorsed by Ford. Original procedural geometry, not OEM CAD. Native WebGL2 replaces per-face Canvas sorting on supported browsers; a single batched mesh and per-part transform texture retain selection, isolation, peel and exploded views. Canvas fallback remains. The Graphics & motion panel provides quality presets, adaptive resolution, 30/60 FPS animation caps, analytic metallic lighting, ghost cutaways, slow-motion engine animation/crank scrub and schematic flow overlays. Transparent surfaces are approximate and excluded from GPU picking (select them in the parts list). Motion is conceptual; timing chain movement, exact cam profiles and valve timing, turbo fluid dynamics and real shadows are not implemented. No external runtime libraries, textures or paid assets; standalone index.html remains offline-capable. Performance targets are not benchmark guarantees. The additional turbo teardown is schematic, not a Ford parts-count or fitment reference.

V4.0.1: dedicated single-sample GPU picking framebuffer avoids multisample edge-ID mixing; explicit GLSL integer precision; first-frame error check and Canvas recovery. Run `node tests/smoke.cjs` for model geometry and JavaScript smoke tests. Browser/GPU compatibility and actual FPS require device testing.

## V5 live diagnostics (experimental)
Open **Live OBD-II**. Desktop Chrome/Edge Web Serial over HTTPS, ELM327/STN compatible serial adapter, 11-bit CAN 500 kbps PCM 7E0/7E8. Close FORScan before connecting. Choose adapter baud; supported standard Mode 01 PIDs discovered before polling. No arbitrary commands, programming, clearing or active tests. Real hardware not tested. Standard generic data only; Ford enhanced data via FORScan CSV import in Workshop V3. The OBD demo is synthetic; data sources cannot mix in a recording. Record warm closed-loop stationary idle and 1500–2500 RPM, export CSV locally, then compare. Test marker and scan duration included; sequential readings not simultaneous. Live recording is in memory and stops when hidden; export before leaving. No network transmission of logs. Browser serial support and drivers vary. Avoid user interaction while driving and WOT with unresolved lean symptoms. Generic ratio channels are shown as SAE ratios without assuming AFR/lambda conversion.
