# Multi-Vehicle Mechanical Explorer v20.2

## V20.2 • Placement evidence

See [review notes](ACCURACY_AUDIT.md) and filter [the component register](COMPONENT_AUDIT.csv) by Review status. No installation has service approval.

## V20.1 • Chassis inspection

Open [road Focus RS](https://grittymcduff.github.io/FocusProject/?vehicle=rs&view=chassis) or [Escape FWD](https://grittymcduff.github.io/FocusProject/?vehicle=escape15-fwd&view=chassis). Complete vehicle starts with housings fitted. Use Cutaway to reveal internals. The outline and suspension connections are educational. Use the source panel to check placement evidence before service.

## V20.0 • Dealership Pilot Edition

[Pilot setup and workflow](PILOT.md)

Open Pilot for a multi-make service desk. Personal orders share My Garage on this origin. Use de-identified examples, verify each vehicle, and export a backup before clearing storage. Scanner comparisons and reference reviews are observations only.

## V19.26 • Raw recording recovery

A rejected raw CSV leaves the previous trend and selected reading available for review. Print and journal actions still refer to that recording. Clear recording removes the chart and warning. A rejected comparison file leaves both logs in place and requires renewed comparison confirmation.

## V19.25 • Recording replacements

Rejected CSV or TSV files leave the current recording and original sample count in place. If a replacement would reduce a full checkpoint to summary only, the previous checkpoint remains. New results are then session-only. Download them and keep the source file before leaving. Explicit Clear and Reset still clear data as labeled.

## V19.24 • Editing imported codes

Adding or reordering codes retains the imported module and status of codes still in the field. Removing a code drops its associated labels. Retyping it later counts as manual entry. Reimport the original report to recover removed labels. A new confirmed import replaces the code set.

## V19.23 • Service code handoffs

In My Garage, enter service codes or import a supported report. Choose Service code report for a technician or owner copy. Saved vehicles can attach the code report to a work order. EV observations remain separate. Generic reference journal saves also preserve imported labels and status warnings. This does not establish module compatibility or provide a live connection.

## V19.22 • Scanner status on handoffs

Owner and technician previews and printouts list codes held out of ranking due to scanner status. New journal reports retain this list and copy it into attached work order updates. Order printouts combine cautions from all updates as historical evidence. Check current status independently. Older records remain unchanged and may show cautions only in the report body.

## V19.21 • Shared fault statuses

Use one code and one status per CSV row or XML fault record. Multiple codes sharing a nonempty status or conflicting status fields prompt review. Affected codes remain visible but cannot drive ranked checks. A historical code repeated with only unknown status also stays on hold. Symptoms and separate readings are assessed independently.

## V19.20 • Module context

XML faults can inherit a name from the nearest Module, ECU, System or ControlModule container. Explicit fault module labels take precedence. Unnamed or ambiguous containers reset inherited names. A generic container status does not establish a fault status. Review unknown labels against the original scanner report.

## V19.19 • Scanner metadata

Upload one CSV with headers or XML report (4 MB maximum). Use explicit DTC or Code fields. XML source and vehicle tags support direct text, value or content attributes, or one plain Value, Text or Name child. Field, Property, Entry, Item and Meta containers may identify a tag by name or key. Ambiguous values or unsupported nested structures in recognized tags stop import. Check the original report for unrecognized vendor fields and module status. This is format support, not scanner certification.

## V19.18 • Scanner identity review

XML leaf elements and attributes matching SelectedVehicleProfile or GarageVehicleID must agree with the open entry. CSV and XML check explicit VIN, VehicleVIN and VehicleIdentificationNumber fields for conflicting nonempty values. The confirmation shows only the last six characters of a VIN in standard format. Compare the full original report with the vehicle. Garage descriptions do not authenticate VINs. Proprietary or missing fields may go undetected.

## V19.17 • Fault-code CSV checks

My Garage checks Selected vehicle profile and Garage vehicle ID on every row when provided. Explorer export samples and Explorer sample number must match the file length and row sequence when present. A mismatch leaves the previous codes and scanner labels in place. Untagged reports still require manual confirmation. Matching tags cannot authenticate the vehicle or detect omissions before export.

## V19.16 • Cooling views

The cooling group keeps engine components in installed coordinates when hiding the vehicle wireframe. Set Explode to zero when comparing positions. The competition Focus RS RX shows an illustrative rear cooling layout. Select the road RS for front cooling.

## V19.15 • Coolant landmarks

The 2021 Escape hybrid layouts show cap C ahead of cap B as viewed from the bumper. Chevrolet Trax item 5 now links to both the pressure cap and the tank. The model does not establish which coolant to use or where to fill it. Verify the exact vehicle manual before service. Never open a hot cooling system.

## V19.14 • Shared diagram landmarks

Placement cards now link to the appropriate Volvo US oil and fuse illustrations for both XC60 configurations. Some technical pieces share a bay landmark. Their links require a passing alignment check and do not establish separate measurements or verified geometry.

## V19.13 • Check placement before using the model

After interpreting a scan on the active model, open Explore by finding and expand Placement evidence. The count includes related model elements with a linked diagram landmark or visible photo detail. It does not measure diagnostic certainty or verified fit. For manual codes, the same review is available under Common issues.

In the 3D view expand the named part below the related component picker. Selecting another target updates its diagram, photo and limitations. Schematic-only elements have no confirmed installed location. Consult current service information for the exact vehicle before work.

## V19.12 • Dealership demo without a scanner

Choose **How to use · Demo → Workshop demo · Focus RS**. This starts a fictional road Focus RS case regardless of your current vehicle.

1. Move the chart slider from the first to the sixth sample. Compare short-term correction at idle and at higher engine speed.
2. Choose Next and add P0174. Show why the scanner code is preserved but excluded from the suggested checks. Remove it to compare.
3. Choose Next and preview the technician report. Switch to Vehicle owner to review the explanation and cautions. Close the preview and choose Finish.

The walkthrough uses six synthetic readings with the regular scan parser and screening logic. It does not connect to a vehicle, prove adapter compatibility or save a case. Use a clean browser profile when presenting to avoid exposing personal information elsewhere in the app.

## V19.11 • Workshop identity checks

When a saved garage vehicle changes profile, powertrain or name, or becomes unavailable, its open case and maintenance editors pause writes. A nickname change alone is allowed. Copy maintenance draft text and export unsaved cases before leaving. Case recovery copies depend on local storage availability.

Opening an unavailable garage link keeps these editors separate from shared catalog records. Open My garage and select the intended vehicle or explicitly return to shared catalog records. Verify the vehicle again before entering readings. These browser-side checks cannot synchronize simultaneous writers across devices.

## V19.10 • Changing vehicle configuration

Saved Garage diagnostics use separate checkpoints for each powertrain and catalog profile. Returning to the same configuration can restore its prior checkpoint. Matching older checkpoints continue to work in place. If another tab changes or removes the vehicle, reopen My garage before saving. Checkpoints are browser-local and do not replace original scanner exports.

Journal history remains with the vehicle. New entries tagged for a different configuration are excluded from the attachment picker. Verify older entries without configuration labels manually. A recovered draft tagged for another configuration remains readable for review. Reopen its original configuration to resume it. Check the active note before saving when changing the powertrain in the same tab.

## V19.9 • Attach evidence to a work order

For a saved vehicle, interpret a scan and choose Save report and prepare work order. This immediately saves a journal copy. Select a new or existing order, enter the concern or next step in Vehicle journal, review the attachment and save the update. Only that final action adds it to the order.

You can also select a previously saved journal entry, including an EV observation or raw reading. Each update can include one entry from the same vehicle. It preserves the source entry ID, save time, label and text in the order history and backups. Review private details before printing. Marked simulations and other work orders are excluded. Manually entered text and unmarked files still require verification.

Draft recovery retains the selection when there is accompanying note text. An attachment alone is not a draft. The saved source stays in the journal if you leave before updating the order.

## V19.8 • Recover a technician note

Check the status beneath the journal text after typing. Reopen the saved vehicle on the same browser and expand Recover draft to review, resume or discard a note. Multiple drafts can coexist. Review the selected order and its current progress before saving a recovered update.

Drafts are local and visible to anyone using the same browser profile. They stay outside journal exports, garage backups and service totals until saved. Clearing the text deletes its active draft. Storage failures or clearing browser data can prevent recovery. Simultaneous writes are not transactional.

## V19.7 • Vehicle work orders

Open a saved vehicle in My garage. Enter the concern in Vehicle journal, expand Work orders and select Save work order update. Save note still creates a standalone journal entry. To continue later, use the work order count on the vehicle overview, check the selected order, enter the new findings and choose a progress status. Each save adds a dated journal entry. Printing includes the selected order’s saved updates in chronological order.

Work orders use local browser storage and are included in garage backups. Save before leaving and back up before clearing browser data. An already changed order blocks stale updates, but simultaneous writers are not transactionally synchronized. These manual notes do not establish authorization, payment or verified repair. Use a separate disposable garage for demonstrations.

## V19.6 • Dealership walkthrough

1. Select the road Focus RS in a disposable browser profile. Open Diagnose and choose Try sample CSV. Point out the simulation label and six synthetic readings.
2. Open Technician report. Verify the vehicle, review the source and inspect the supporting evidence. The preparation time is separate from the recording date. Garage identifiers distinguish saved entries and do not confirm a VIN.
3. Switch Report audience to Vehicle owner. The summary keeps the technical findings and warnings below it. Add a question in the preview, then use Print / save PDF. Preview notes are temporary and the audience selector only changes the print document. Review all included identifiers and notes before sharing.
4. Close the preview and clear the sample. For an EV raw chart, select a channel and sample, then choose Print selected reading. The reading alone cannot establish battery health.

The walkthrough demonstrates software behavior. Physical scanner compatibility and diagnostic performance require separate validation.

## V19.5 • Screening practice files

Code-only CSV and XML imports reject recognized simulation labels before replacing vehicle codes. Raw recording charts can show practice readings. Explicitly saved simulated readings remain labeled and excluded from vehicle totals.

Source fields include Data source, DataSource, Recording source, Report source, Source and Origin. CSV files containing several source columns or different source values require separate exports. XML checks attributes and leaf elements. Detection depends on English labels such as demo, simulated, synthetic or sample. It cannot authenticate an unmarked file or determine whether a scanner was physically connected. Keep the original export and verify its vehicle, module and recording date.

## V19.4 • Reading scanner status

New CSV and XML imports display status guidance alongside the original module labels. In scan interpretation, a code with only recognized historical or inactive labels contributes no ranked checks or related parts. Independent symptom and recording evidence still applies. Service references remain searchable. Pending, permanent, mixed and unfamiliar labels require confirmation from the original scanner. Neither the labels nor the screening order establishes a current fault.

Status matching uses exact English phrases, ignoring case. Numeric bit fields and vendor-specific meanings are not decoded. Reimport older reports to use structured labels. Replacing the code field manually clears imported context.

## V19.3 • Demonstrating a scan

Open Diagnose, then Try sample CSV. The built-in example uses synthetic data. During simulation, the scan form pauses code-linked service research, estimates and scanner uploads. Try the trend controls or technician preview. Explicitly saved demo reports remain labeled as simulations. Use a disposable garage entry for demonstrations because ordinary manual notes remain real records.

Reopen the vehicle to resume its saved diagnostic checkpoint. Clear exits the simulation with a blank form. Further edits can replace the previous checkpoint. Unmarked third-party files cannot be authenticated.

## V19.2 • Scanner context

In Diagnose, upload a TopScan CSV or XML report and confirm the vehicle. Review each module and status before interpreting. CSV uses a single code column alongside Module, ECU or System and Status, DTC Status or Fault Status. XML supports attributes or direct fields on the same record. Missing and ambiguous labels show as unknown. Nested parent metadata is not inferred. Repeated identical combinations collapse.

Labels survive local diagnostic resume and appear in interpreted scan reports. Editing codes detaches labels. Ranking and research still use five-character codes and cannot establish active status. Keep the original export for subcodes, timestamps, manufacturer detail and freeze frames.

## V19.0 • Component evidence

Select a model part to see diagram and photo support separately. Model checks links to the [online inventory](COMPONENT_AUDIT.csv). [Scope and limitations](ACCURACY_AUDIT.md) apply even when all automated checks pass.

## V18.3 • Focus cooling and installed locations

Open the [road RS cooling view](https://grittymcduff.github.io/FocusProject/?vehicle=rs&view=cooling) or the [RX competition view](https://grittymcduff.github.io/FocusProject/?vehicle=rx&view=cooling). The counts refer to modeled pieces, including individual fan blades. They cannot establish completeness. Read the [placement review](ACCURACY_AUDIT.md) before relying on locations.

## V18.2 • Main model wireframe

The technical model starts with **Wireframe on** and **Explode** at zero. Drag the model to orbit the vehicle and select components through the outline. The amber ring marks the selection. Zoom toward the selected part or assembly. Use the bottom-right toggle to reframe the assembly without the vehicle, then toggle again for vehicle context. The switch resets zoom and pan and keeps the selection and rotation. It starts on again after a reload.

The shell represents approximate installed positions with panels closed. Moving the explosion slider separates parts from their installed locations. Use zero for placement comparisons. Showroom, engine bay, translucent X-ray and guided presentations retain their own views.

## V18.1 • Vehicle X-ray
Select a component in **Parts**. The amber shape marks its approximate installed position. A ring helps locate small pieces. Choose **Expand** or **Vehicle X-ray** on the main model, then drag the wireframe or use Side, Top, Front or 3/4. Front and top presets label the sides from the perspective of a seated occupant. Close the view or press Escape to resume. Tap the small X-ray heading to collapse the preview.

This view uses the 16 full component models with closed panels and zero explosion. Existing mounting estimates and source limitations apply. The separate EV and partial garage diagrams have no equivalent component meshes.

## V18 engine inspection

Choose **Explore → Compare photo**. Load a local JPEG, PNG or WebP (15 MB maximum), then choose **Frame engine bay**. Use the model controls to match your camera angle. Adjust the overlay with the opacity, size, offset and rotation sliders. On a phone, switch between Controls and Model. Close the comparison panel to hide the image or choose **Remove photo** to discard it. Images stay in memory and are reduced to a maximum of 1,920 pixels on the longest side. They are excluded from exports and autosaves.

Use **Vehicle presentation** to select a manual landmark on supported models. Open **Model checks** for sources and unresolved positions. For a turbo engine, try **Diagnose → Common issues → P0299**, explore related components and choose **Trace intake path**. Animated dots require WebGL 2. The connections illustrate component order. Only applicable service information can establish actual routing and repairs.

[Accuracy review](ACCURACY_AUDIT.md) · [Quick-pick coverage](FLEET.csv) · [Onboarding](ONBOARDING.md)

**Diagnose** opens an in-page workspace. Enter codes or interpret a report to rank related issues by supporting observations. Switch to Explore, then back to Diagnose to resume the report. **My garage** is a full tab. Choose a saved vehicle to resume its latest diagnostic inputs and report. Catalog sessions and individual garage IDs are stored separately.

## Diagnostic autosave
Changes are kept in local browser storage. Simulations do not replace real checkpoints. Standard diagnostic recordings up to 3,000 samples and 160,000 serialized characters can reopen interactively if space permits. Larger recordings retain report text. Raw trend imports retain a reading summary. Keep source files for reimport. Service record matches are recalculated and may require a connection or another variant selection. **Reset diagnostics** removes the current checkpoint without deleting journals or cases.

Check the save status for storage errors or competing tabs. Clearing site data also clears checkpoints. Autosaves are outside the garage backup. Save important reports to the journal and export it separately.

**Owner forums, Reddit & reported fixes** offers external vehicle searches and an optional code-only Stack Exchange lookup. Record your own retest outcome in a saved vehicle to find it again by code.

Use **Diagnose → Interpret codes / CSV** or open a garage record. Enter DTCs or choose **TopScan / TopGuru report** and confirm the vehicle. [Matching and cost limitations](SERVICE_DATA.md) apply.

[US service records](SERVICE_DATA.md) are available in My garage and quick-pick previews. Search NHTSA communications, compare recall listings, check program mentions and calculate labor from a shop quote.

Use **All vehicles** beside the workshop selector. Search a vehicle or paste a VIN. Select **Review VIN** and then **Decode VIN** to send it to NHTSA. Open a saved match or preview a catalog entry. Custom vehicles stay in this browser. Use the public request link to propose shared additions without personal data.

## Quick-pick models
In My garage enter an exact year and model such as **2022 Nissan Rogue** or **2025 Tesla Model Y**, save the entry and expand Explore. The [363-entry register](FLEET.csv) distinguishes partial assemblies from pending research. These models are separate from the full workshops.

Open **My garage** and select a vehicle to see **Model checks**. Linked models show release comparisons and unresolved details. Entries without a reviewed match stay pending. The electric workshop checks its own geometry when opened.

[Vehicle accuracy audit](ACCURACY_AUDIT.md) covers all 17 modeled configurations, corrections, reference links and unresolved placements.

Explore 16 combustion and hybrid configurations plus a dedicated electric workshop. Select a vehicle in the header or open the [Focus RS](https://grittymcduff.github.io/FocusProject/?vehicle=rs). The 3D model is illustrative. Obtain current manufacturer service information for the actual vehicle.

## Ford diagram review
Open Vehicle presentation and select an A–H callout to highlight the location. The road RS uses Ford E213537. Escape variants use the [2021 Ford manual, pages 335–337](https://www.carmanualsonline.info/ford-escape-2021-owners-manual/34). Positions and sizes are schematic.

## Model checks
Expand Model checks in the vehicle controls, or below specifications for the Ariya. These compare selected fields against reviewed reference values offline. A geometry match does not certify OEM fit, routing or service suitability. See [onboarding](ONBOARDING.md).

## [Focus RS transmission view](https://grittymcduff.github.io/FocusProject/?vehicle=rs&view=transmission)
Vehicle left is negative X. The US driver side is on your right facing the front bumper. The road RS clutch now meets the crank opposite the timing drive. Owner observation and the [cp-e driver side mount listing](https://cp-e.com/products/xflex-ford-focus-st-driver-side-mount) inform orientation. Exact gearbox, axle and differential dimensions are illustrative.

## [Ford phone dashboard](https://grittymcduff.github.io/FocusProject/dashboard.html)
Open in iPhone Safari, use Share → Add to Home Screen and enable Open as Web App if offered. Launch online once and check Options for offline readiness. Review while parked. Select the 2016 Focus RS or 2021 Escape 2.0L and import an OBDLink CSV from Files. Use engine RPM and unit-labelled channels. Untagged recordings require owner verification. Each profile saves its own tile choices. Recordings stay in memory. No direct iOS MX+ connection or CarPlay projection.

## Parked engine dashboard
Open Live OBD-II and select a USB serial scanner in a Web Serial browser, or choose Simulated demo. Open Large gauges. For iPhone see the [CarPlay companion setup](ios/README.md). The browser cannot launch Apple CarPlay.

## Multi-vehicle workshop planner
Open My garage and expand Workshop planner to review open cases and print per-vehicle repair plans. Enter temporary odometer and weekly mileage estimates to project saved reminder thresholds. Custom and electric profiles retain their separate journals.

## Replay integrity and signal coverage
New JSON exports include sample counts. Local replay checks counts, shows gaps and repeated timestamps, and counts available readings per signal. Legacy files remain supported. Adapter behavior requires physical validation.

## Ariya energy visualization
Explore drive and regenerative energy direction in the rotating AWD model. Reduced motion defaults to static arrows. Illustrative paths convey direction only, without measured torque or cable locations.

## US recall research
Garage profiles show offline NHTSA campaign records for the 1996 and 2020 F-150, 2016 Focus, 2021 Escape, 2017 Trax, 2015 Rogue, 2023 Ariya and 2024 XC60. Each snapshot links to the source API. Always check VIN applicability and repair status separately.

## V12 • Evidence and handoffs

Confirm a symptom to receive a focused question. Reports rank checks by the variety of supporting inputs before raw counts. They cannot assign a failure probability. Use **Technician report**, **Print follow-up summary** or **Print comparison** to preview selected information and add a temporary question before printing. Check sensitive information before sharing.

## 2023 Nissan ARIYA ENGAGE+ e-4ORCE

[Open the US electric workshop](https://grittymcduff.github.io/FocusProject/?vehicle=ariya) directly or choose Nissan in the vehicle selector. Rotate the schematic, compare dual-motor and battery views, review EV symptoms and estimate trip energy. Add the vehicle to My garage for separate records, CSV trends and journal backup. No gasoline screening or direct Nissan module access is provided.

Source · [Nissan US 2023 brochure, PDF pages 8–10](https://www.nissanusa.com/content/dam/Nissan/us/vehicle-brochures/2023/2023-nissan-ariya-brochure-en.pdf#page=8). Rated range and charging figures are estimates. The schematic uses published wheelbase, length and height. Track, component envelopes and body surfaces are illustrative. Verify equipment and ratings on the specific vehicle.

## V11.3 • Recording integrity

**Diagnose → Interpret codes / CSV** accepts an optional original sample count after loading an external recording. Enter the number of samples reported by the scanner, excluding header and unit rows, then interpret again. A mismatch pauses fuel pattern suggestions. Matching counts alone cannot establish completeness.

Explorer CSV exports repeat a sample number and total. The importer flags missing rows, reordered sequences and duplicates with unchanged metadata. The checks cannot detect edits with renumbered rows or samples that were never recorded. Raw channel charts exclude these metadata fields.

The engine bay preset now centers the compartment on all profiles. Illustrative assemblies may be shared across trims. They cannot establish fitment or exact routing.

## V11.2 • Nissan Rogue SL

Open [FWD](https://grittymcduff.github.io/FocusProject/?vehicle=rogue-sl-fwd&view=bay) or [AWD](https://grittymcduff.github.io/FocusProject/?vehicle=rogue-sl-awd&view=bay). In Vehicle presentation use the numbered menu to highlight locations from [Nissan’s 2015 Rogue manual](https://www.nissanusa.com/content/dam/Nissan/us/manuals-and-guides/rogue/2015/2015-Nissan-Rogue-owner-manual.pdf#page=363). PDF pages 363 and 373 informed relative positions and accessory drive geometry. Page 99 covers a blinking malfunction indicator. Dimensions and clearances are illustrative. Do not use the model as a service diagram.

## V11.1 • Focus RS details

The 2016 road model uses the supplied wheel, shifter and front three-quarter photographs as visual references for the split spokes, five recessed lugs, satin trim, stitching and front lamps. The intake bands are illustrative. WebGL smooth finishes use procedural reflections and projected tire contact shadows. No source photos are redistributed. Shapes, materials and locations remain approximate.

## V11 diagnostic workspace

- Open **Interpret codes / CSV** or a garage vehicle and expand **Coverage** for the configuration, guided topics, available model links and manufacturer documents. A catalog entry represents an illustrative model. The coverage panel does not certify hardware or VIN applicability.
- Confirm a symptom suggestion before interpretation. **Explore by finding** focuses related components on the active model. Shared evidence can have multiple explanations.
- The garage follow-up dashboard summarizes unresolved tests and compares an optional temporary odometer reading to recorded reminders. It does not assess roadworthiness or modify your service book.
- Failed case edits now create local recovery snapshots when space permits. After reopening Cases, expand an interrupted draft and restore it as a separate case. Review the copy before discarding any other versions. Snapshots use this browser and vehicle workspace, outside normal backups. Clearing storage removes them.
- New live CSV exports repeat the exported sample count. Diagnose and Compare flag missing complete rows even when the remaining CSV parses cleanly. Count checks alone cannot detect recording gaps before export or substitutions of equal length.

### Primary references checked for V11

[Ford 17B32 Supplement 2, page 1](https://static.nhtsa.gov/odi/tsbs/2019/MC-10153980-9999.pdf) describes possible smoke and coolant loss on certain 2016–17 Focus RS vehicles. This historical program ended May 31, 2019. [1996 Ford owner guide, PDF page 71](https://www.fordservicecontent.com/Ford_Content/catalog/owner_guides/96f12og1e.pdf#page=71) distinguishes flashing Check Engine behavior. Neither document authorizes a parts diagnosis from symptoms alone.

If case saving pauses, select each **Unsaved** case and use **Export selected case**. Reload after saving every draft, then import each file as a separate case. If snapshot storage also fails, drafts live only in memory. Browsers may suppress exit warnings, particularly on mobile.

Case labels show the original recorded source. A simulation keeps its label after edits and JSON transfers. Start a new case for vehicle observations. Unclassified cases lack a recognized source label. Imported labels are unverified.

In service history, **Show records** filters the list. Totals cover the full journal excluding tagged simulations. Simulated reminders remain visible without due alerts. Unclassified entries count toward totals. Exports include every record.

**Review simulations** in the ownership overview opens saved demo and simulated CSV records. The overview excludes those records from totals and reminders. Unclassified records remain included. Source labels are unverified and text mentions alone do not change totals.

In Compare, use **Previous gap** and **Next gap** to inspect each affected sample position. Multiple missing channels at one position share a stop. Entirely unavailable channels are excluded. Skipped rows are marked at the next imported reading.

Compare charts preserve highs and lows when simplifying long recordings. Dots mark isolated values around gaps. Sample positions use imported row order. A pause between complete rows may be invisible.

If a CSV ends with a short numeric row, reload the completed export. Compare pauses differences and Diagnose keeps code and symptom evidence while withholding fuel pattern suggestions. A file that ends cleanly between rows can still be incomplete.

In Compare, choose **Use report filters** for coolant at least 75°C and fuel status Closed Loop or 2. Verify status codes, mappings and units with your scanner. Stationary screening requires recorded zero speed. These are screening criteria only.

## V10.12 • Which samples counted?

In Diagnose → Compare recordings, expand Which samples counted? to see the first applicable reason for each stationary combined-trim inclusion or exclusion. Select a reason to inspect the first example. Chart positions count imported samples from one. Skipped rows are counted separately. Counts describe the current filters and do not establish a diagnosis.

## V10.11 • Mapping review

In Diagnose → Compare recordings, each log has numbered columns. Choose manually when several headers match one measurement. Duplicate assignments and conflicting bank labels for short- and long-term trim block calculations. A different labeled bank in each log blocks the change summary. Missing bank labels require manual verification. Reset mappings restores automatic selections for one recording and clears comparison confirmation.

## V10.10 • Matched measurement pairs

In Diagnose → Compare recordings, each log needs separate actual and commanded columns labeled with the same mixture type (AFR or lambda). Fuel rail pressure errors require the same supported pressure unit (Pa, kPa, MPa, bar or psi) and an explicit matching gauge or absolute reference. A missing or incompatible pair leaves that result blank while other channels remain available. Verify the mappings, sensor identity and operating conditions before interpreting a result. Header checks cannot verify the underlying measurements.

## V10.9 • Comparison units

Under Diagnose → Compare recordings, inspect each log’s unit summary. Supported explicit coolant, speed, trim and load units override fallback settings per channel. Speed uses km/h internally. Unlabeled values show assumed units. Check mappings and units against the original export before confirming. Conflicting or unsupported bracketed units on these channels block the comparison.

## V10.8 • Scanner import review

Under Diagnose → Interpret codes / CSV, load a CSV or TSV and expand Review import. Inspect recognized and unused headers, units and counts. Speed charts use km/h and coolant and intake temperatures use Celsius. Explicit mph and Fahrenheit inputs are converted. Supported units can appear in parentheses, square brackets or a dedicated row directly below the headers. The separate row must match the column count and contain only recognized unit tokens or blanks. Check your export when a channel is missing. Raw custom-vehicle charts continue to use original values.

## V10.7 • Report sources

In My garage → Search vehicle history, filter by the original source of a new scan report. Journals, cases and service drafts retain source labels. A CSV labeled by its author as vehicle data remains an import. Simulation mentions are a separate keyword filter. Legacy records without metadata stay unclassified. Labels are descriptive, may survive edits and cannot authenticate imported backups.

## V10.6 • Search vehicle history

In My garage, open a saved vehicle and expand Search vehicle history. Search journal text, case symptoms and test notes, or maintenance details. Filter by record type or mentions of simulation. Dates use local journal time, the latest case update and the entered service day. A simulation label reflects words in the saved text. Unmarked entries have no implied verification. This view only reads saved records for the selected entry.

## V10.5 • Raw scanner trends

For custom entries without gasoline screening, open Recorded values and choose a CSV or TSV with a unique header for each channel. Use decimal points and comma, tab or semicolon separators. The chart follows file order, keeps the source units and shows gaps. Save the selected reading to the journal before closing. Files remain local and are excluded from backups. Limits are 8 MB, 50,000 samples, 128 columns and 500,000 cells. A source label is supplied by the file and cannot confirm a vehicle identity.

## V10.4 • Custom powertrains

Open a custom entry in My garage to select its powertrain. Previously saved entries start as unknown unless identified as Tesla. Choose gasoline only when confirmed to unlock the generic gasoline screening workflow. Diesel, hybrid, unknown and other custom entries offer generic code definitions and journals. Battery electric entries support journals and raw recording charts. Catalog profiles retain their existing tools. A saved choice is owner-supplied and does not verify an engine or module.

## V10.3 • U.S. quick picks

In My garage, filter by make or model or choose a popular vehicle. Tap a year, review the description and save. Global search also offers Quick add. The [ranking and model-year notes](POPULAR_US.md) cover 50 sales groups and 363 model-year choices. These are offline shortcuts for personal records. The 16 modeled configurations remain separate.

## V10.2 • Before and after

Open Diagnose → Compare recordings. Load baseline A and follow-up B. Verify the mappings, units, warm filter, closed-loop status and recording conditions. Confirm the files belong together. Each stationary range requires three qualifying samples per log. Source labels come from the files and are unverified. The comparison uses sample averages and cannot establish whether a repair worked.

## V10.1 • Owner tools

Use Diagnose → Interpret codes / CSV to describe an issue. The offline guide uses keywords and asks you to confirm a symptom. Add a code or recording for more context. Supported reports can highlight related parts directly. Open a saved vehicle in My garage to review expenses, cases and mileage reminders. No current health assessment is inferred from missing records.

## V10.0 • Connected workshop

- **My garage** lists saved vehicles first. Give identical vehicles different nicknames. Selecting an exact duplicate asks for confirmation. Use **Open model and workshop** to work with its private history. The root URL remembers the last opened configuration in this browser. Explicit vehicle links take precedence.
- **Explore** keeps the engine and sensor controls together. Hide desktop sidebars, use fullscreen in supported browsers, or open Controls on a phone. Search finds saved cars, catalog profiles, components, issue descriptions and five-character trouble codes.
- **Diagnose** brings together Interpret codes / CSV, Common issues, Case manager, Compare recordings, workshop references and supported simulators. The sample is simulated. Select a chart channel and scrub by sample index. Gaps represent missing readings. Recorded ranges are descriptive. Interpretations require confirmation against vehicle-specific service information.
- **Live data** opens the existing read-only tools on compatible profiles. The Model T and 1996 F-150 have no direct adapter connection here.
- **Maintenance** shows a service timeline, mileage reminders and optional expenses in USD. Totals include only entered amounts. Start a case from a report or send it to a maintenance draft for review. These shortcuts require the matching workspace. Retain original logs separately.

### Garage recovery

Choose **My garage → Backup and restore**. A private JSON download includes saved and removed vehicles, journals, cases and service histories, including shared catalog records for this site. It excludes unsaved input, raw recordings and device preferences. Save those recordings separately. Keep backups secure. Import accepts this format up to 32 MB, checks known record types and vehicle associations, skips identical values and aborts on conflicting stored records. Review the count before confirming. Reload after restore to reopen the imported histories. To inspect a conflicting backup safely, open the site in a separate browser profile and restore there.

Run `sh tests/run.sh` and point `EXPLORER_URL` to the local root URL with trailing slash for `tests/workspace-browser.py`, `tests/connected-browser.py`, `tests/backup-browser.py` and the earlier browser suites. Run `UPGRADE_FROM=v9.2 python tests/upgrade-browser.py` for a disposable offline migration test.

## V9.2 • Garage removal

In My garage, use Remove beside a saved vehicle or Remove from garage on its detail page. Check the short ID before confirming. Removed vehicles and their records stay in this browser. Expand Removed vehicles and choose Restore to bring one back.

## V9.1 • What’s new and engine animation

Select **What’s new** immediately before **How to use · Demo** to browse the [feature overview and changelog](CHANGELOG.md). Both are available in the offline shell. Use **Try the guided demo** to explore the selected vehicle.

With WebGL 2, the default engine view starts moving automatically. **Stop animation** beside Sensor labels holds the current crank position. **Start animation** resumes motion. The same control remains available on vehicles without live sensor labels. Explicit view links and reduced-motion preferences open paused. Static Canvas rendering has no animation.

After editing the release data in `index.html`, run `node tests/changelog.cjs --write` to update the Markdown copy. Run `sh tests/run.sh`, `python tests/highlights-browser.py` and `python tests/offline-browser.py` against a local server. Set `EXPLORER_URL` if the server uses a different address from http://127.0.0.1:8123/.

## V9.0 • My garage and diagnostic reports

[Open the workshop](https://grittymcduff.github.io/FocusProject/)

1. Choose **My garage**. Try `2017 Chevy Trax`. Confirm the year, engine, trim and drivetrain before adding a catalog vehicle. Each addition creates a separate car. A nickname helps distinguish identical vehicles.
2. For a vehicle outside the catalog, enter a year, make and model and select **Save as custom vehicle**. Code screening, CSV interpretation and a vehicle journal work immediately. A matching 3D model is optional. Reopen the entry to review potential new catalog matches. Linking a confirmed configuration keeps the journal ID.
3. Enter codes and an optional symptom, import a CSV, or choose **Try sample CSV**. Read the observations and proposed checks, then save the report to the vehicle journal. Unknown codes require an exact vehicle and module reference.
4. On a matching catalog entry, choose **Open model and workshop**. The top **Interpret codes / CSV** button opens a report for the active workspace. Related topics can highlight parts in Common issues. The final numeric sample can populate mapped sensor labels when supported. Stop live sessions first.
5. **Live OBD-II → Interpret recording** reads a snapshot of the recording without downloading anything. **Export CSV** retains the file. Reopen it using the report tool, or import both files in **Workshop V3 → Compare datalogs**. Interpret CSV A/B reads the original labeled columns, independently of manual chart mappings.

### Evidence limits

The interpreter recognizes the app's recording format and a subset of external headers. Use explicit units such as `STFT (%)`, `LTFT (%)`, `Coolant Temp (C)`, `Engine RPM`, `Vehicle Speed (km/h)` and `Fuel Control Status`. Only closed loop or numeric status 2 qualifies. Missing speed, temperature or loop status is never filled in. Fahrenheit coolant headers convert to Celsius. Untagged files require manual identity checks. Profile and garage tag mismatches are rejected. The direct report importer accepts files up to 8 MB.

The comparison uses the existing stationary screening windows and at least three qualifying samples per group. Combined fuel correction is calculated per sample by multiplying the two correction factors. The idle pattern uses an illustrative 10% correction and 8 percentage point contrast. These are screening heuristics, not factory thresholds. The number of supporting observations orders checks and does not represent failure probability. A range describes the recording only. Verify with current service information. This release adds no diagnostic commands or manufacturer module coverage.

### Data and privacy

Optional **Decode VIN** sends the entered VIN to [NHTSA vPIC](https://vpic.nhtsa.dot.gov/api/) only on request. The decoder does not store the VIN. Verify the returned description, particularly trim, before adding a car. Manual creation works offline. Journal entries, saved reports, service history and cases are browser-local. Clearing site data removes them. Export important records separately. Journal JSON is a readable archive. There is no cloud sync or automatic restore. The hosted explorer counts an open and the first model interaction through GoatCounter, with no cookies, VIN, vehicle or diagnostic data. Use Usage and privacy below the sources to opt out. Existing catalog case and service keys are unchanged. Open the shared catalog workspace to return to those records.

### V9 checks

Run `sh tests/run.sh` and serve the repository root, then run `python tests/garage-browser.py`, `python tests/report-browser.py` and `python tests/guide-browser.py`. Set `EXPLORER_URL` if the server is not at localhost port 8123. VIN responses are mocked and the recording test uses the simulator.

## V8.5 • How to use

Choose **How to use · Demo** at the top of the page. Expand a topic for help with the current profile or select **Start guided demo** to try the selected vehicle. Open a door, inspect the engine bay, move the explosion slider, scrub the engine cycle and isolate a component related to a symptom. The cycle uses a static cutaway when WebGL 2 is unavailable.

Finish, Guide index, Close and Escape return the model to its previous state. The tour uses the existing renderer and does not initiate a scanner connection or write service records. The help topics cover navigation, assembly tools, graphics, troubleshooting, supported scan workflows, cases and local record backups.

Run `python tests/guide-browser.py` with a local server at port 8123 or set `EXPLORER_URL`. Set `SCREEN_DIR` to an existing directory to capture tour screens.

## V8.4 • 2017 Chevrolet Trax LT AWD

[Showroom](https://grittymcduff.github.io/FocusProject/?vehicle=trax-lt-awd&view=showroom) · [Engine bay](https://grittymcduff.github.io/FocusProject/?vehicle=trax-lt-awd&view=bay)

This US configuration pairs a 1.4L ECOTEC turbocharged four with a six-speed automatic and all-wheel drive. The [2017 Chevrolet brochure](https://www.auto-brochures.com/makes/Chevrolet/Trax/Chevrolet_US%20Trax_2017.pdf) lists four-wheel discs on AWD models and rear drums on FWD models. Its dimensions table supplies wheelbase (100.6 in), length (167.2 in), width (69.9 in) and track (60.6 in). The model uses five scene units between axles. The [GM Family 0 engine summary](https://en.wikipedia.org/wiki/GM_Family_0_engine) is a secondary reference for bore and stroke. Verify the engine and market before applying specifications.

The shared crossover model has Trax-specific grille geometry, body proportions, roof rails and AWD components. Trim, internal dimensions, plumbing, motion and component placement are illustrative. Common issues connects P0299 to boost topics and links AWD concerns to the rear coupling. These are investigation prompts. Generic read-only engine data requires a compatible adapter. GM enhanced diagnostics and AWD controller access are unavailable.

Run `sh tests/run.sh` and, with a server at localhost port 8123, `TRAX=1 python tests/matrix-browser.py`. Set `EXPLORER_URL` for other server addresses.

## V8.3 • 2020 F-150

[2020 showroom](https://grittymcduff.github.io/FocusProject/?vehicle=f150-2020&view=showroom) · [V8 engine bay](https://grittymcduff.github.io/FocusProject/?vehicle=f150-2020&view=bay) · [1996 showroom](https://grittymcduff.github.io/FocusProject/?vehicle=f150&view=showroom)

The 2020 profile represents a US Regular Cab 4×2 with an eight-foot box, 5.0L Ti-VCT V8 and ten-speed automatic. The [2020 Ford sales brochure](https://www.auto-brochures.com/makes/Ford/F-150/Ford_US%20F-150_2020.pdf) documents the 141.1-inch wheelbase, powertrain combinations, 32 valves, dual injection, independent double-wishbone front suspension and four-wheel disc brakes. See the powertrain, standard equipment and dimensions tables. The model shares a procedural cab and box with the earlier pickup. Body surfaces, dimensions, cylinder phases, routing and placement are illustrative. Bore and stroke remain unverified.

Try P0308 in Common issues to locate the plug, coil and both injectors for cylinder eight. A code indicates an area to investigate. The 35 topics include automatic transmission symptoms. The 2020 profile supports the generic read-only interface, with no new manufacturer commands or physical adapter validation. Each model year stores its own cases and journal. The original 1996 URL and storage keys remain unchanged.

Run `TRUCKS=1 python tests/matrix-browser.py` to exercise both trucks. Run `python tests/ford-flows.py` to check overlay endpoints for both pickups and the Model T.

## V8.2 • Two rear-drive Fords

- [1925 Ford Model T Touring](https://grittymcduff.github.io/FocusProject/?vehicle=model-t&view=showroom) has a side-valve four, three opening doors, transverse springs, wood-spoke wheels, a planetary transmission and a torque tube. Its 31 investigations use mechanical observations. There is no OBD interface.
- [1996 Ford F-150](https://grittymcduff.github.io/FocusProject/?vehicle=f150&view=showroom) represents the regular cab with an eight-foot box, 4.9 L EFI six, manual five-speed and rear drive. Try the tailgate and the engine bay. Its 35 investigations include manual code matching for cylinders 1–6. Use a compatible external scanner. The workshop's CAN adapter does not cover this truck.

The [period Ford manual](https://www.gutenberg.org/files/46206/46206-h/46206-h.htm) describes earlier Model T systems, including thermosyphon cooling and splash lubrication. The [1996 Ford guide](https://www.fordservicecontent.com/Ford_Content/catalog/owner_guides/96f12og1e.pdf#page=306) covers the powertrain and shows 4.9 L service points on printed page 307. Secondary references cover the [Touring body and track](https://en.wikipedia.org/wiki/Ford_Model_T), [L-head engine](https://en.wikipedia.org/wiki/Ford_Model_T_engine), [pickup wheelbase](https://en.wikipedia.org/wiki/Ford_F-Series_(ninth_generation)) and [300 six](https://en.wikipedia.org/wiki/Ford_straight-six_engine).

Both original procedural models normalize the wheelbase to five scene units. Body contours, clearances, hose paths, panel motion and cycle phases are illustrative. Confirm equipment and modifications on the actual vehicle. The Model T bonnet lifts as a unit for visibility.

Run `sh tests/run.sh` for regressions. With the site running at localhost port 8123, run `FORD_PAIR=1 python tests/matrix-browser.py` for six presets on both profiles at desktop and phone widths. Run `python tests/ford-flows.py` to check that the body visibility controls preserve the Ford flow paths. Set `EXPLORER_URL` to override the server.

## V8.1 • 2016 Focus RS road car

[Showroom](https://grittymcduff.github.io/FocusProject/?vehicle=rs&view=showroom) · [Engine bay](https://grittymcduff.github.io/FocusProject/?vehicle=rs&view=bay) · [Cabin](https://grittymcduff.github.io/FocusProject/?vehicle=rs&view=cabin) · [Underbody](https://grittymcduff.github.io/FocusProject/?vehicle=rs&view=under)

The road RS uses its own procedural bodywork. A private set of 48 photographs informed the profile, hood, swept lights, intake openings, wheel spokes, spoiler, tail lamps, diffuser, interior, engine compartment and underfloor. The archive and original images are excluded from the repository and the application. No photographs or traced image textures are required at runtime.

The side silhouette uses the visible axle separation as a five-unit reference. The tire diameter is roughly 27% of that separation. The other proportions, panel seams, lighting, paint, covers, plumbing and mountings remain visual approximations. Perspective and wheel variants limit dimensional comparisons. The gauges are static, and the diagnostic overlays remain separate from their artwork. No manufacturer dimensions, diagnostic commands or service procedures were inferred from photos.

Use the presentation controls to open the hood, doors and hatch. The bay camera is centered closer to the intake and cover. Switch to Technical for the engine assemblies. The optional `view` query accepts `showroom`, `bay`, `cabin`, `under`, `xray` or `technical`. Omitting it retains the original startup view.

With the local server running, `python tests/focus-browser.py` verifies the showroom link, renders nine RS frames, opens the hatch and a door, and checks the battery guide link at phone width. Captures are local and contain only generated model views.

## V8.0 release

- **Vehicle presentation** offers showroom, bay, cabin, underbody, technical and X-ray views. On narrow screens, use Controls to choose a preset and Model to return. Find components in the assembly navigator. Enter and Space select a focused part name.
- **Common issues** contains 397 profile-specific guide entries, including shared topics, across 12 configurations. Enter codes, choose Match codes, then Explore related parts. Amber identifies related components and blue marks the selection. Clear highlights removes the model annotations. These associations cannot confirm a failure.
- **Live OBD-II** can display a simulated, recorded or supported live sample on the model. Pin baseline compares mapped readings within the same source and profile. Δ is the signed difference and pp means percentage points. Sequential samples are not simultaneous. Recheck operating conditions before interpreting a change.
- **Rogue transmission review** checks manually supplied evidence against [Nissan NTB15-084c, page 1](https://static.nhtsa.gov/odi/tsbs/2017/MC-10109245-9999.pdf). It requires T32 confirmation, reported judder and a stored P17F0 or P17F1 from a separate TCM report. Rogue Select S35 is excluded. No new bus commands are sent. Confirm current VIN applicability with Nissan.
- The [2015 Rogue press kit](https://usa.nissannews.com/en-US/releases/us-2015-nissan-rogue-press-kit) gives wheelbase 106.5 in, length 182.3 in, width 72.4 in and front/rear tread 62.8 in. These ratios inform the nominal body envelope and track. The display uses five units between axles. Trim, mirrors, overhang distribution, powertrain coordinates and hose routing remain illustrative.
- V8 uses original procedural material shading, smooth body panels and an approximate ground shadow. No new licensed images or external runtime resources are required. The 3D geometry is not scan-derived.

### Testing V8

Run `sh tests/run.sh`. With the static server and Python dependencies described below, run `python tests/matrix-browser.py` for six presets per configuration, `python tests/diagnostic-browser.py` for guided evidence and baseline checks, and `python tests/upgrade-browser.py` for a disposable offline journal upgrade from V8.0 (set UPGRADE_FROM=v7.7 to check commit c639e1c). The upgrade test requires Git history. The matrix alternates desktop and phone widths by configuration. Set REVERSE_VIEWPORT=1 to swap them. Chromium software rendering does not establish physical GPU speed.

### Release history

Earlier sections describe the feature set at the original milestone. Current coverage and limits are above.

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


## V6 multi-vehicle release

The application retains its dependency-free standalone HTML architecture. The selected vehicle is encoded in the URL query parameter `vehicle`; the valid profile IDs are `rs`, `rx`, `escape15-fwd`, `escape15-awd`, `escape20-awd`, `escape-hev-fwd`, `escape-hev-awd`, and `escape-phev-fwd`. The 2021 US-market configurations are based on the [Ford Escape order guide](https://media.ford.com/content/dam/fordmedia/North%20America/US/product/2021/escape/2021-Escape-Order-Guide.pdf).

- The original Focus models, GPU renderer and legacy road RS case storage key are retained. Escape meshes use a distinct schematic builder with cylinder-count, turbo, drivetrain and hybrid differences.
- Escape engine animation and flow overlays are idealized educational graphics, not validated firing order, valve timing, exact fluid routing, CAD or service specifications. Original RS-specific interactive routing/fault workshop is restricted to the road RS; generic Workshop V3 case, comparison, simulator and connector functions are available across profiles. Hybrid assemblies are educational only: no high-voltage access or service.
- Vehicle switching reloads the page. An active adapter or demo blocks switching; unsaved live recordings and imported log files trigger a warning. Export recordings and retain original CSVs before switching. Saved cases use profile-specific local storage keys. Untagged legacy case imports remain supported in the road RS profile; tagged cases and live CSVs cannot be imported into a different selected profile. Untagged external CSV identity must be verified manually. The selected profile is user-declared, not a VIN or ECU identity check.
- Existing experimental generic SAE Mode 01 protocol is unchanged. Ford enhanced PIDs, direct FORScan bridge, verified hybrid-module data and real hardware tests are not implemented. V6.1 adds experimental generic PCM DTC reading as described below. Keep all vehicle communication read-only and all cases/logs local.
- Tests: `node tests/smoke.cjs` and `node tests/multi-vehicle.cjs`. These are structural and calculation smoke tests, not a browser, offline-cache, GPU or vehicle-adapter validation. Export existing cases before browser testing. Test selection for all profiles, Canvas and WebGL2, switching with unsaved logs, case export/import, real reload and offline navigation before publishing.


## V6.1 diagnostic release (experimental)

- Live OBD-II now reads generic PCM stored, pending and permanent emissions-related DTCs through fixed SAE services 03, 07 and 0A. The existing serial polling loop performs these requests at a scan boundary; code reading is blocked during recording. Only the 7E8 PCM is supported. Strict count and ISO-TP frame sequence checks reject malformed or incomplete responses; no response is unknown, never a clean bill of health. Common code descriptions are informational and not repair instructions. JSON reports identify the selected profile and synthetic/vehicle source.
- Dashboard filters: all generic channels, fuel and mixture, air and boost, engine operation/hybrid context. A focused polling option reduces requested PIDs during fuel-trim testing; unsupported channels remain blank. No enhanced Ford PIDs, hybrid battery data, arbitrary CAN, code clearing, active tests or programming.
- Live data highlights a warm closed-loop stationary idle versus raised-RPM correction contrast and explicitly marked KOEO MAP/BARO disagreement. These are screening heuristics, not manufacturer thresholds or proof of a fault. Additional CSV mapping fields: MAP, TIP, BARO, purge and module voltage. Compare only matching units.
- Workshop V3 > Compare datalogs > FORScan saved-file refresh: select an existing CSV via the browser's read-only file picker. Refresh manually or optionally every five seconds while the analysis page is visible. Matching headers preserve column mappings; changed headers require re-verification. This is a local saved-file workflow, not direct FORScan integration or a scanner connection. If FORScan only exports on demand, re-export to the selected file. File replacement or revoked permission may require selecting it again. Ordinary CSV import remains available.
- References: [SAE J1979 CAN service and DTC data layout](https://icanhack.nl/knowledge-base/diagnostics/obd-ii/), [ELM327-compatible adapter behavior](https://www.scandoc.de/en/develop/elm327.html). No proprietary Ford code definitions or wiring data added.
- Run `node tests/smoke.cjs` and `node tests/multi-vehicle.cjs`. Structural, geometry, import, DTC/ISO-TP, allowlist and correlation tests pass. Real browser runtime, offline behavior, adapter/vehicle communications and file-picker behavior still require device validation.


## V7.0 provisional vehicle presentation

Open **Vehicle presentation · provisional V7** above/below the Graphics & motion controls. This release builds an original curved procedural presentation layer for all eight profiles while retaining every original mechanical component ID and diagnostic feature.

- Showroom, X-ray, cabin, engine-bay, underbody and technical presets; front/rear camera controls; selectable paint and separate schematic fallback.
- Curved hood, roof, glazing, fenders, bumper surfaces, grilles, lamps, alloy wheel spokes and exterior trim. Hood, hatch and four doors rotate around shared illustrative hinges. Front/rear door skins, windows, cards and handles move together; mirrors follow the front doors. Opening is visual only and not collision-checked.
- Cabin: representative seats, steering wheel, dash, instrumentation, selector/pedals, console, door cards and cargo floor. RX is an illustrative race cockpit, not an accurate competition vehicle. Escape variants share provisional body and cabin assets; model-specific trim options and measured dimensions are not implemented.
- Engine-bay appearance: cover, airbox, ribbed housings, curved hose and loom meshes, connectors and packaging. Cosmetic routing is explicitly unverified and is not tied to live sensors or repair instructions. Use Technical / Original schematic for the earlier functional geometry.
- Existing WebGL2 renderer extended for two-axis rigid panel articulation and material categories; Canvas fallback supports the presentation geometry and X-ray. No external libraries, models, textures or runtime downloads. PBR, GLB assets, collision handling, measured proportions, exact trim, true shadows, cockpit camera and detailed castings remain future work.
- Original smoke tests and expanded V7 structural tests pass for all eight vehicle profiles (finite geometry, original IDs, six shared hinge pivots, distance-preserving rotations, showroom/X-ray/legacy visibility, paint override, turbo-specific visual pipe). No visual screenshot, browser GPU benchmark or hardware validation performed by the development environment. Report actual visual issues using screenshots. This is a provisional visual foundation, not a finished photorealistic vehicle or OEM CAD.


## V7.1 manufacturer navigation and additional SUVs

The vehicle selector now groups profiles alphabetically by manufacturer (Ford, Nissan, Volvo), retaining existing URL IDs and separate local case storage. New US-market configurations:

- `rogue-sl-fwd`, `rogue-sl-awd`: 2015 Nissan Rogue SL, 2.5L naturally aspirated four-cylinder, Xtronic CVT; conceptual variable pulley and belt assembly, mechanical AWD shaft only on AWD.
- `xc60-b5-awd`: 2024 Volvo XC60 B5 AWD, turbocharged 2.0L four-cylinder, eight-speed automatic, conceptual 48-V mild-hybrid system.
- `xc60-t8-awd`: 2024 Volvo XC60 Recharge T8 AWD, turbocharged 2.0L four-cylinder, eight-speed automatic, plug-in hybrid with conceptual rear electric motor rather than a mechanical propeller shaft.

Sources: [Nissan US specifications](https://usa.nissannews.com/en-US/releases/2015-nissan-rogue-specifications), [US EPA XC60 configurations](https://www.fueleconomy.gov/feg/PowerSearch.do?action=noform&baseModel=XC60&make=Volvo&path=1&srchtyp=ymm&year1=2024&year2=2024), [Volvo US model-year announcement](https://news.cision.com/volvo-car-usa/r/volvo-car-usa-announces-full-2024-model-year-pricing%2Cc4194307).

All four profiles use a shared provisional SUV mechanical builder with profile-specific drivetrain differences, original exterior accents and cabin proportions, V7 viewing presets, and isolated case records. Actual engine layouts, trim packages, component locations, wiring, enhanced PIDs and scanner compatibility are unverified. The existing generic 7E0/7E8 diagnostic protocol is experimental for these vehicles; no manufacturer-specific diagnostics or high-voltage access is added. All twelve structural profiles and previous diagnostic regression tests pass; browser and hardware validation remain pending.


## V7.2 engine architecture onboarding contract

Every selectable vehicle must map through ENGINE_IDS to a source-linked ENGINE_ARCHITECTURES entry with matching cylinder count. Missing or inconsistent architecture now fails model construction and regression tests. Shared engine IDs are appropriate for genuinely shared powertrains, not merely the same cylinder count. Each engine entry records identity, bore/stroke where supported, injection, timing-drive status, cycle, provisional mesh parameters and a reference URL. Unknown data stays unknown; artistic pitch, runner and cover parameters are not measured OEM dimensions. Published Escape bore/stroke figures are rounded inch-to-mm conversions. Ford's legacy media PDF may redirect; archived text was accessible but the page screenshot was not. Verify against a retained manual before service use. Volvo engine codes require market/vehicle confirmation.

The shared modeling platform now varies bore radius, relative piston travel, cylinder pitch, intake geometry and injection topology; adds distinct sculpted cover concepts and source-led architecture features (QR25DE chain/phasers, direct-injection pump on documented Ford profiles, hybrid power-split and Volvo propulsion interfaces). The original RS and RX meshes remain intact; RX internals are unverified. These are engine-specific schematic foundations, not independent OEM CAD or validated plumbing. Phase, lift, placement and castings remain conceptual unless explicitly documented. No new enhanced PIDs or vehicle commands are enabled.

### Required onboarding checklist for future vehicles
1. Identify market, model year, engine code, transmission and drivetrain variants.
2. Gather manufacturer specifications and legitimately accessible service/catalog references; record source and applicability.
3. Add an explicit engine architecture entry or justify reuse of a genuinely identical engine. Record unknowns, rather than borrowing another engine's specifications.
4. Implement and test engine-specific rotating assembly, fuel delivery, valvetrain/timing, intake/exhaust, lubrication, cooling, PCV/EVAP, accessories and sensor inventory. Keep provisional geometry distinct from verified facts.
5. Add transmission/drivetrain and hybrid variants; no high-voltage service or undocumented diagnostic commands.
6. Validate finite mesh, cylinder count, relative motion, topology and source presence; run both existing regression suites. Verify browser rendering and actual hardware separately before making accuracy claims.
7. Add model-specific references, local case isolation, and manufacturer navigation automatically via registry. Do not describe any vehicle as finished or service-accurate until reference-led geometry and routing have been validated.

Tests enforce architecture mapping, cylinder count, reference presence, port/direct fuel topology on the shared platform, relative piston travel, and prior twelve-profile regression coverage.


## V7.3 — engine detail parity pass
All eight engine families have explicit ENGINE_DETAIL_PROFILES and a second geometry layer covering crankcase, sump, head, cam cover, fastener bosses, sealing rims, cam supports, curved intake/exhaust branches, timing guides, accessories, lubrication, cooling, ventilation and wiring. Turbocharged profiles receive additional illustrative turbo parts; naturally aspirated profiles do not. Fuel-specific seals and electrified thermal interfaces are conditional. Original component IDs and diagnostic anchors are preserved; no new diagnostic commands. Each of the twelve profiles receives 106–126 new part instances. The existing shader/Canvas mesh format remains unchanged.

This is a consistent subsystem coverage pass, not equal total part counts or independently verified CAD. Detail parameters are artistic, and generic modeling helpers are still shared. Some meshes overlap earlier schematic surfaces; cutaway removes added casting envelopes but exact collision and packaging are unverified. No verified service locations or routing are implied. Race, Volvo and other unknown engine specifications remain unverified. Browser/GPU and adapter testing remain necessary.

Future onboarding must define ENGINE_DETAIL_PROFILES as well as ENGINE_ARCHITECTURES and ENGINE_IDS, with source-backed mechanical distinctions and unknowns explicitly noted. Regression tests require all twelve profiles to have the covered groups, correct conditional turbo topology, preserved original identities, valid meshes, and a provisional 150k triangle budget. This is a structural budget, not an FPS measurement.

## V7.4 mobile navigation
Phones and smaller touch screens use sticky Model / Parts / Details / Controls tabs, one document scroll, a stable small-viewport canvas, larger tap targets, and full-width vehicle selector. The Controls tab retains the model preview. Touch starts in scroll mode: tap to select, use Enable orbit to rotate, and lock orbit to resume scrolling. Desktop layout and mouse controls remain. Part rows persist across selection and visibility changes. Structural checks pass; actual iOS Safari/Android touch and viewport behavior require device validation.

## V7.5 vehicle issue guide
Common issues in the header opens 25 prioritized diagnostic topics per profile, with symptoms, confirmation checks, conditional repairs, searchable text and component links. Topics share applicable general diagnostic entries; ordering is editorial, not measured prevalence. Selected campaigns/bulletins have direct NHTSA document links and VIN applicability cautions. Links resolve to illustrative components or related assemblies, not exact service locations. No automatic diagnosis or parts replacement. RX topics are conceptual competition troubleshooting, not reliability statistics. New profiles must pass 25 unique issue and model-anchor checks. Browser navigation and deployment remain unverified.


## V7.6 — evidence-linked diagnostics, adapter report, replay

- Common issues accepts manually entered diagnostic trouble codes; matching topics are restricted to the selected profile's issue guide. Live OBD matches successfully decoded DTCs and recorded warm closed-loop stationary fuel-trim contrasts against the same library. Open related issue guide after disconnecting or stopping the demo, then use the existing component links. These are investigation prompts, not diagnoses, failure probabilities or repair mandates. No new scanner commands or enhanced PIDs are enabled.
- Adapter and supported channels reports the identity from the existing ATZ handshake, configured serial baud and CAN protocol, and monitored PIDs advertised in the existing capability discovery. Export JSON locally. Identity is not authenticated; absent PIDs may indicate incomplete discovery, not confirmed lack of support.
- Export replay JSON after stopping a recording. Import the JSON in the selected vehicle profile with no live adapter or demo active; scrub samples or play at 1×, 4× or 10×, using recorded time gaps clamped to 30 ms–10 s. Replay uses the existing metrics, plots, findings and issue matching, with explicit file-declared vehicle or synthetic source labels. It does not overwrite live recordings or query an adapter. Historical DTC reports are separate; replay does not infer codes. Playback pauses when the panel or document is hidden. No background work or upload. JSON limit 20 MB and 18,000 samples.
- New recordings cannot append to prior connection epochs. Cross-session or different-source DTC and recorded-sample evidence is not combined. Invalid/mismatched replay files and nonfinite/nonmonotonic samples are rejected. The manual guide accepts generic and selected manufacturer code hints, but unsupported codes remain unmatched.
- Structural regression tests cover evidence applicability, closed-loop screening, duplicate codes, replay validation, wrong vehicle/source, malformed times and values, and prior functionality. Browser interaction, real scanner hardware, and public deployment still require validation.


## V7.7 — on-model sensor labels, service journal and guided investigations

- Live OBD-II → Show sample on 3D model displays the latest supported readings or a frozen replay/recording sample, with source and freshness labels. The overlay follows visible modeled components in both WebGL and Canvas; values use generic OBD units and logical model anchors, not measured sensor mounting locations. Missing channels remain absent; command percentages are not measured physical flow. No new vehicle commands. With a live connection, the existing read-only polling continues while the model is visible; return to Live OBD-II to disconnect. Live labels are suppressed when stale (12 seconds, checked periodically) or the document is hidden; disconnect clears live labels. Use only when safely stationary.
- Service history is a separate local journal for each selected profile, including maintenance, repairs, modifications and diagnostic results, odometer, optional user-entered next-due mileage and notes. Add/edit/delete records, search, check mileage-based reminders and export JSON. Backup imports merge without overwriting conflicts; wrong profiles, invalid dates and malformed data are rejected. Cross-tab changes are checked before writes. There is no cloud sync, VIN separation, automatic service interval database, or scheduled notification; export backups before clearing browser storage.
- Each of the 300 issue-guide entries has a five-step guided investigation: safety/applicability, baseline, confirmation, conditional repair and verification. Enter observations and outcomes, copy into a journal draft and explicitly save. These guides are not factory repair procedures, automatically diagnosed faults or guaranteed repairs.
- Structural checks cover all profiles' sensor anchors, missing-value and profile isolation, 300 guided investigations, service record validation, deduplication and conflict rejection. Existing regression checks pass. UI/browser interaction, actual scanner hardware and GitHub Pages deployment have not been independently verified. No external imagery, manufacturer CAD or texture files were incorporated in this release.

## V7.8–7.10 • rendering and sensor navigation

Engine and bay lines now use continuous tube frames and rounded bends. The body preview has revised bumper corners, a joined hood edge, cabin vent assemblies and procedural WebGL reflections. All added surfaces and routes are illustrative. No external textures or new manufacturer data are included.

In Live OBD-II, start the simulated demo or open a supported recording. Send a sample to the model and choose **Locate reading…**. The model selects a representative component in its assembly and enables sensor labels. Use Isolate to see an obscured selection. A measured value can describe a system rather than the selected part itself. This association does not identify a failed part. Live readings expire after 12 seconds or pause when the page is hidden. Frozen samples retain their source label. The picker reuses the same mapped sample across frames.

### Regression checks

Run `sh tests/run.sh` with Node. For browser checks install Python Playwright and Pillow, start `python -m http.server 8123 --bind 127.0.0.1` at the repository root and run `python tests/browser.py` and `python tests/sensor-browser.py` in a second terminal. Set CHROMIUM to the browser executable if outside /usr/bin/chromium. Use a trusted local instance. Screenshots default to /tmp/explorer-views and can be redirected with SCREEN_DIR. Review the images for seams, framing and obscured parts. Pixel range checks only detect blank views. Software WebGL and narrow viewports cannot establish mobile hardware performance.

See [BACKLOG.md](BACKLOG.md) for acceptance checks and open reference needs.

## V7.12 • rotating assembly

Wrist pins now run parallel to the crankshaft on every profile. The Focus retaining clips follow the pin axis. The static rod endpoints and the pose calculation share the wrist pin center. Regression tests compare transformed rod ends with journal and pin centers every 15° through two crank revolutions. The model uses normalized units, illustrative connecting rod lengths and idealized valve events.

### Reference review

The source URLs are stored in `ENGINE_ARCHITECTURES` and linked from Vehicle presentation. The following checks apply only to the named fields.

| Engine key | Evidence and scope |
| --- | --- |
| rs23 | Ford owner manual table lists 87.5 × 94 mm and firing order 1-3-4-2. |
| qr25de | Nissan 2015 Rogue press kit lists 89 × 100 mm. |
| b420t2, b4204t57 | Volvo support tables list four cylinders for each code. Confirm market and vehicle code separately. Bore and stroke remain unknown. |
| escape15, escape20, hybrid25 | The legacy Ford specification link returned a general HTML page during review. Treat existing dimension entries as pending revalidation. |
| rx20 | Secondary article only. No verified bore, stroke or service dimensions. |

None of these references establishes exact hose paths, component coordinates or material appearance.

## V7.13 • evidence and rendering

Vehicle presentation now identifies the scope of each reference. The WebGL renderer caches finish parameters and base colors when building the mesh and skips pose calculations for hidden parts. Paint and articulation remain dynamic. Run `python tests/material-browser.py` against the same local server to check paint changes and showroom restoration. See [ONBOARDING.md](ONBOARDING.md) for evidence, modeling and release checks.

Run `python tests/offline-browser.py` on localhost to test service worker control, an offline query-string reload, an isolated storage sentinel and the Canvas fallback with WebGL disabled. This test uses a fresh context. An upgrade from an earlier release with a populated service journal remains a separate check.
