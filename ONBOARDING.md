# Vehicle onboarding and evidence review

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
