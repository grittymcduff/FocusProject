# Workshop development

## V7.8 • completed
- Shared swept geometry for engine and bay lines across eight architectures. Rounded corners retain endpoints and transported frames prevent abrupt seam changes. Existing routes remain illustrative. No new vehicle measurements.
- Run `sh tests/run.sh` for geometry, profile, diagnostic and protocol regressions. Passed all three suites.

## Open acceptance checks
- Validate dimensions and routing per architecture against dated manufacturer drawings. Record market, engine code, source URL, page, units and usage rights before changing geometry status.
- Compare body, cabin and bay landmarks for each trim with licensed references. Record texture licenses and attribution before distribution.
- Expand Chromium coverage to each view on each profile and measure hardware frame times on representative devices.
- Require documented manufacturer support, read-only allowlist review, negative fixtures and hardware confirmation before enabling enhanced diagnostics.
- For onboarding, add a unique profile, architecture mapping, presentation and detail records, storage isolation tests and browser coverage. Verify existing profiles and offline upgrades before release.

## V7.9 • completed
- Matched hood and fascia stations, added corner returns, shoulder panels, vent assemblies and procedural studio reflections. No external assets. All Node suites passed.
- Chromium Focus RS showroom review confirmed central gap closure. Remaining seams at the windshield and fenders, faceted bodywork and opaque glazing need further refinement.

## V7.10 • completed
- Added source-aware channel navigation and cached per-sample model targets. Kept existing storage keys and OBD command allowlist. All three Node suites and the Chromium phone-width synthetic demo, RPM selection and stale-state checks passed.

## V7.11 • completed
- Chromium WebGL2 checks passed on 12 profiles, alternating 1280 × 850 and 390 × 844, with one of showroom, cabin or bay per profile. Reoriented the cabin camera toward the instrument panel after visual inspection. Node regressions passed. Hardware and complete view-by-profile coverage remain open.

## V7.12 • completed
- Corrected pin axes, Focus clips and rod alignment. All Node suites passed including 49 crank angles per cylinder across 12 profiles.
- Audited engine references in README. Replace the redirected Ford Escape PDF and revalidate the three Escape architecture entries before relying on their dimensions.

## V7.13 • completed
- Reference scope appears beside the source link. Cached WebGL finishes and base colors and skipped hidden pose calculations. No measured hardware speedup claimed.
- Final regression run passed all three Node suites, the 12-profile Chromium matrix, mobile synthetic telemetry and expiration, paint restoration and offline Canvas reload. See ONBOARDING.md for release and evidence review.
- Outstanding validation includes service worker upgrades with populated records, physical devices and vehicle hardware. Extend guided workflows only with evidence scoped to each drivetrain. No manufacturer commands added.

## V8 development
Track remaining work here through release. Reference validation, illustrative modeling, interaction tests and hardware verification have distinct scopes.

- **V7.14** Show source-scoped swept volume and Nissan exterior dimensions. Node regressions passed.

- **V7.15** Add articulated small ends, pin bosses, bearing webs and head flange details. Node regressions passed.

- **V7.16** Model tapered turbo scrolls, flanges, runner collars and accessory vents. Node regressions passed.

- **V7.17** Align bay hose clamps and connect loom branches with selectable terminals. Node regressions passed.

- **V7.18** Fit running gear to arches and refine glass, trim and Rogue dimensional ratios. Node regressions passed.

- **V7.19** Add driven-axle bellows, suspension mounts and seat hardware. Node regressions passed.

- **V7.20** Added smooth panel normals, procedural material grain, GGX highlights and a projected showroom footprint. Fixed the X-ray pass when cutaway ghosting is off. Node suites passed and the Focus RS showroom rendered in Chromium WebGL2.

- **V7.21** Link findings to highlighted assemblies and compare readings to a pinned sample. Node regressions passed.

- **V7.22** Expand investigation coverage and check Nissan bulletin prerequisites against TCM reports. Node regressions passed.

- **V7.23** Batch visible WebGL ranges and add keyboard selection and six-view browser coverage. Node regressions passed.
