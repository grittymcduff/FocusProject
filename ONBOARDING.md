# Vehicle onboarding and evidence review

## V19 component review for every change

1. Inventory every configuration through VEHICLES, popularChoices or a dedicated renderer adapter in tests/component-audit.cjs. Include alternate layouts, wiring and hidden parts. Leave absent geometry pending.
2. Obtain matching manufacturer figures and actual photos independently. Check market, model year, powertrain, trim, view direction and scale. Compare mounted parts in neutral pose. Record only visible facts and stable source links in partEvidence or the partial layout data. Flag disagreements and missing views. Keep unsupported routes illustrative. Never propagate evidence by similar name across configurations.
3. Run node tests/component-audit.cjs before regeneration. Review changed vertices, names and sources, remove stale evidence, document discrepancies and update expected counts. Run node tests/component-audit.cjs --write and inspect the CSV diff. A fingerprint tracks change, not truth. Dedicated renderers need explicit inventory maintenance.
4. Run sh tests/run.sh and EXPLORER_URL=http://localhost:8519/ python tests/component-browser.py with the app served at that address. A stale inventory fails the regression suite. Human source comparison remains required.

## V18 release checks
Confirm the market, manual revision, year, engine and transmission. Record the figure, view direction and unresolved areas in ACCURACY_AUDIT.md. Use independent landmark order checks, then inspect the rendered installation. Never infer a year range from appearance alone. Regenerate garage checks with `node tests/model-audit.cjs --write` after review. Run `sh tests/run.sh`, then run the reference and intake browser tests against EXPLORER_URL. Use `python tests/mazda-sources.py` for the separate HTML source check. Review changed drawings visually before updating any fingerprints.

## Quick-pick reference models
Run `node tests/fleet.cjs --write` to regenerate [the register](FLEET.csv). Use `python tests/check-fleet-pdfs.py DIRECTORY` with the original PDF filenames to check page identity and visually review changed figures. Run the fleet browser test alongside the other garage tests. Preserve separate figures where manuals show multiple engines. A figure identifies a layout example and does not establish trim availability.

For wiring, track circuit connectivity and physical routing separately. Require build-specific manufacturer diagrams for pins, connectors, splices, grounds and harness branches. Keep unresolved paths hidden and label projected paths approximate. Do not infer circuits from a fuse housing or assign harnesses from adjacent years.

## Every intake and release
Apply the same review to every make and powertrain. Confirm exact configuration and market, then compare dimensions, wheel positions, drivetrain layout, component sides, routing and diagnostic anchors with applicable manufacturer references. Record gaps and inferences in the model report. Unlinked entries, including quick picks and VIN results, stay pending. Never borrow evidence from the active viewer or a nearby trim.

After reviewing source or geometry changes, run `node tests/model-audit.cjs --write` to refresh garage reports, then `sh tests/run.sh`. This regenerates reports from local comparisons only. Check separate renderers live and test garage, popular and Ariya workflows in Chromium. New renderers need the same missing-part and evidence checks.

## 1. Identify the configuration

Use a stable ID for a specific model year, market, engine and driveline. Record trim, emissions package, build range, and the source for any engine code. Keep unknowns explicit. Add a record to `VEHICLES` and map its ID in `ENGINE_IDS`. Check the menu, URL selection and profile switch warning. A shared nameplate alone cannot establish shared parts or control modules.

Keep existing IDs and storage namespaces. Preserve the historical Focus RS case key. Test cases, service books, CSV imports and replay files for the new ID and a mismatched ID. Use synthetic data in a clean browser profile. Never commit customer logs, VINs or adapter identifiers.

## 2. Record evidence per claim

| Field | Required record |
| --- | --- |
| Applicability | Model year, market, engine code, drivetrain and exclusions |
| Source | Publisher, document title, revision, stable URL, page or table and date checked |
| Measurement | Stated value and unit, datum, coordinate transform and any stated tolerance |
| Interpretation | Directly documented, calculated with formula, illustrative, or unknown |
| Asset rights | Creator, license version, attribution, redistribution and modification terms |
| Review | Reviewer, conflicting sources and remaining checks |

A document may support a bore diameter without supporting cylinder spacing. Leave unsupported geometry illustrative. Check links for redirected HTML, wrong-market revisions and unit changes. Update `referenceScope` and the README with exactly which fields were checked. Keep unverified dimensions null for new architectures. A normalized animation fallback is a display choice.

## 3. Build the model

1. Add or reuse `ENGINE_ARCHITECTURES` and `ENGINE_DETAIL_PROFILES`. Check cylinder count, aspiration, injection, hybrid equipment and supported systems independently. Ensure a phase array corresponds to the additive angle convention in `enginePose`.
2. Use X along the crankshaft, Y up and negative Z toward the front of the displayed vehicle. Document any transform from a source drawing. Keep measurements separate from display scaling. Check rod endpoints, valve clearance and component interference over the whole cycle.
3. Inspect every line termination against its mating part. Check bends for pinching, self-intersection and routing through other components. Match each diagram edge to a representative selectable part or disclose missing coverage.
4. Add body stations and hinge pivots in the presentation builder. Check both sides, doors, hood, hatch, wheel openings, glazing, cabin and bay. Preserve diagnostic anchors and storage compatibility. Review cutaway, isolation, paint changes and picking with the moving panels open.
5. Avoid embedding copyrighted drawings or textures without rights. Include attribution with the distributed app if required.

## 4. Limit diagnostic claims

Map supported readings to components, with units and pressure reference explicit. Keep synthetic, replay and live sources distinguishable. Cover missing data, stale samples, mismatched profiles and unsupported responses. Check guided issues for applicability, evidence limitations and conditions that require professional diagnosis.

For an enhanced read-only channel, record manufacturer documentation for the applicable ECU version and request, expected response structure, scaling, units and availability. Review the command allowlist and negative fixtures independently. Capture consented, redacted hardware evidence before enabling a verified label. Keep unverified channels disabled. Never infer a replacement decision from a code alone.

## 5. Release checks

- Update expected profile counts, manufacturer grouping, negative fixtures and relevant coverage assertions. Keep historical profile checks.
- Run the Node and browser commands in README. Inspect screenshots on both narrow and wide layouts. Include the new profile in each view and check keyboard and touch navigation.
- Measure load time, memory, frame time and picking latency on named hardware at a recorded viewport, pixel ratio and quality. Compare with the prior release on the same device.
- Test WebGL2 and Canvas fallback independently. Check offline reload after service worker activation and upgrade with saved synthetic records. Bump the scoped cache version when the app changes.
- Document evidence gaps and failed checks in BACKLOG.md. Record exact coverage with the release commit.

## Post-assembly checks

Run modelAudit after build, engine detail and presentation transforms. Register an independent applicable manufacturer baseline, including a direct source link and page or section. Compare generated geometry or animated travel wherever possible. Never use the current model value as its own expected result. Label feedback and mechanical consistency separately. Unknowns remain visible. Custom garage entries without a generated model have no geometry to check.

Run sh tests/run.sh before publication. The release gate rejects failed comparisons and new engine profiles with no manufacturer baseline. Only rx and model-t are exempt pending exact manufacturer evidence. Record sourced, inferred and unresolved details in [the fleet audit](ACCURACY_AUDIT.md). Add browser checks for separate renderers and both camera directions. Inspect the result against drawings manually. These checks cannot discover errors outside the registered claims.

- Ford RS engine specification table gives 87.5 mm bore and 94 mm stroke. The model normalizes these independently. Direction is a separate regression based on owner feedback.
- [2021 US Ford Escape brochure](https://www.auto-brochures.com/makes/Ford/Escape/Ford_US%20Escape_2021.pdf#page=14) pages 10 and 12–15 supply gasoline transmission, 2.0L AWD and the 180.5 in body length at 106.7 in wheelbase. The envelope uses nominal stations, excluding trim. Equal distribution of the correction across overhangs is illustrative.
- [2023 US Nissan Ariya brochure](https://www.nissanusa.com/content/dam/Nissan/us/vehicle-brochures/2023/2023-nissan-ariya-brochure-en.pdf#page=8) supplies body and axle dimensions. The independent EV renderer checks those stations. No battery or motor installation dimensions inferred.
