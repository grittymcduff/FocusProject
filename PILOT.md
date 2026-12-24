# V20 • Pilot operations

Open [Pilot](https://grittymcduff.github.io/FocusProject/pilot.html) from the main navigation. Personal mode reads the same browser and origin as My Garage. Use a clean browser profile with fictional orders for demonstrations. Local users with browser access can read records. No customer data is required. My Garage backup includes photos in journal records. Keep backups private. Saving full images can exceed local storage. A failed save is not a backup.

## Walkthrough

1. Select New intake, choose a saved vehicle or an exact workshop match, or type any year, make and model. Use the existing My Garage VIN lookup when needed. Confirm vehicle identity manually. Enter a concern and optional assignment, odometer and repair order number.
2. Open Garage & diagnostics for the same personal vehicle. Save a supported report to the journal, refresh the desk and attach that entry under Progress. Only saved, non-simulation journal entries are eligible. Recheck provenance for external reports. A model association does not validate a fault.
3. Record an Inspection with one de-identified image per update. Photos are downscaled JPEG copies. Keep the original separately. Use Freeze frame to transcribe a single module snapshot, including source, time and units. Do not combine banks. Service references show indexed US listings and require family selection. Match VIN eligibility using the official source. Research requires connectivity.
4. Record a Reference check for a particular landmark. Identify the publication, figure, configuration and inspection evidence. A local review cannot promote a shared vehicle model to verified status.
5. Use Scanner comparison alongside [the hardware protocol](HARDWARE_VALIDATION.md). Agreement is restricted to the observed vehicle and session.
6. Add a progress update with separate technician notes, owner explanation and next step. Save before printing. Owner preview omits internal notes and photos, but includes the concern, vehicle nickname, owner explanations and next steps. Check all displayed fields before sharing. Neither audience is a legal authorization.
7. Record a Pilot review using independent findings. Compare equivalent tasks with both durations in minutes. The evaluation counts one latest review per order, includes closed orders and reports baseline minus pilot minutes. Exported JSON excludes vehicle and staff IDs. Exclude practice data by using a different browser profile or database. These are self-reports, not validated productivity claims.

## Optional shared workspace

GitHub Pages cannot run a private account service. This repository includes a separate single-shop loopback server. No personal garage records are imported or sent. It serves the pilot workflow and reference indexes only. It does not host the main diagnostics application. Use a separate OS account and a private encrypted volume outside the web root. Python 3.11+ example

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r pilot_server/requirements.txt
python pilot_server/app.py user alex --role technician
python pilot_server/app.py user lee --role advisor
python pilot_server/app.py user audit --role reviewer
python pilot_server/app.py serve
```

Visit http://127.0.0.1:8060/team/ on that computer. The CLI prompts privately. Re-running user resets that account and ends its sessions. Use `python pilot_server/app.py disable alex` for revocation. Technician and advisor accounts can both append records. Reviewer is read-only. Everyone on the same database can read the shop history including photos. View selectors are not permissions. Sessions expire after eight hours. Sign out before handing off a shared browser. No default credentials. No automatic sync between personal and shared modes.

SQLite defaults to ~/.mechanical-explorer/pilot.sqlite. PILOT_DB can specify a private path. Create consistent backups with `python pilot_server/app.py backup /private/new-copy.sqlite`. Backups include accounts and sessions. Protect them like the original. Test restores in isolation and invalidate sessions before access. This is a small pilot with full history loaded in memory. It is unsuitable for large photo collections. No public hosting, TLS deployment, remote access, production security certification, MFA, automated backup or integration with dealer management systems is included. Keep the loopback binding. Use de-identified data until security, privacy and retention reviews are complete.

## Maintenance

Regenerate the reference index with `python tools/pilot-data.py` after reviewing changes to the vehicle definitions or component register. Run `sh tests/run.sh`, the Chromium suite `EXPLORER_URL=http://localhost:8541/ python tests/pilot-browser.py` against a local server, and `python tests/pilot-team.py` with Flask and Playwright installed. The team test uses a temporary database and disposable credentials.
