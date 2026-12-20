# US service records

## Owner discussions
Search links use the displayed vehicle terms and code only when opened. Enter public terms for a custom vehicle. Automated Reddit and manufacturer-forum ingestion is not enabled. See [Reddit developer access](https://support.reddithelp.com/hc/en-us/articles/14945211791892-Reddit-Developer-Interfaces).

Find mechanic discussions calls the [Stack Exchange search API](https://api.stackexchange.com/docs/advanced-search) with the selected code. The browser checks returned titles, tags and question bodies for the code and ranks vehicle word matches. Up to eight links appear with author attribution and accepted-answer links when available. These leads may concern other configurations. Accepted answers reflect the question author's choice. Owner follow-ups remain personal observations stored locally in the vehicle journal.

## Code correlation
The report importer reads CSV columns or XML elements and attributes named Code, DTC, Fault Code and common equivalents. It looks for five-character codes and ignores subcodes when searching. The report stays in the browser. Confirm the selected vehicle and check module, status and suffixes in the original. Fixtures are synthetic. Vendor-specific layouts may need manual transcription. Use the separate scanner CSV control for sampled readings.

Matches include explicit code mentions, linked recall numbers and selected component keywords. Only a few Focus and Escape configuration conflicts are screened. A bulletin may describe a different engine or trim. No recall match cannot rule out a VIN campaign. Saved quotes in a garage journal and historical service costs are shown on overlapping codes. The subtotal uses your shop inputs only. Quotes and codes never establish a required repair.

Open a saved car in My garage or preview a quick pick under All vehicles. Expand **Recalls, service bulletins, programs & labor**. The selected listing controls the results. Some vehicles have separate hybrid, plug-in or truck series listings. Check each applicable listing. The original smaller offline recall summary remains available separately.

## Evidence and limits

- [NHTSA datasets](https://www.nhtsa.gov/nhtsa-datasets-and-apis) supply public US model-level data. The [manifest](service-data/index.json) records the source URLs, archive member dates, SHA-256 hashes, model names and per-listing counts. Dates are file timestamps, not a guarantee of currency. The index and selected file load on demand with an internet connection. No VIN or garage record is sent by this feature. Hosting requests can reveal the model selected.
- [Recall files](https://static.nhtsa.gov/odi/ffdd/rcl/RCL.txt) include vehicle campaigns, component, report date, description, risk and remedy. The importer removes a leading redundant label from model names. Campaign 23V131000 was cross-checked against the [Ariya API result](https://api.nhtsa.gov/recalls/recallsByVehicle?make=NISSAN&model=ARIYA&modelYear=2023). Other spelling differences, equipment recalls and unmatched variants can leave gaps. Check [open recalls by VIN](https://www.nhtsa.gov/recalls) and consult the manufacturer.
- [Manufacturer communications](https://static.nhtsa.gov/odi/ffdd/tsbs/TSBS.txt) cover submissions from 1995. Search document IDs, manufacturer text, component, symptoms or codes. Search SSM or GSB to find mentions. TSM has no dedicated category in these files. Summaries may reference a document without including the instructions. Match production dates, configuration and supersessions with current OEM information.
- Programs & warranty includes campaign and warranty types plus keyword matches such as customer satisfaction. These may mention unrelated or expired programs. Check [Ford](https://www.ford.com/support/recalls/) or your manufacturer with a VIN for eligibility. An empty result cannot rule out a program.
- The labor calculator multiplies user-supplied hours and rate. It does not retrieve book times. [Mitchell 1 ProDemand](https://mitchell1.com/prodemand/) is a licensed product. No subscription or data feed is connected.
- Indexing covers the shipped quick-pick families and supported road workshops. A custom vehicle may require manual lookup. No road-car equivalence is assumed for the competition RX. No Model T coverage is claimed.

## Refresh

Run `python tools/service_data.py /path/to/new-empty-cache` from the repository root. A populated cache replays the same source files. Review the NHTSA download list and dictionary for changed windows or schema before updating. Each listing groups rows by NHTSA identifier and retains component names for communications. Counts across listings can include the same document several times. Review count changes, missing listings and sample campaigns against the model API. Run `sh tests/run.sh` and point `EXPLORER_URL` at the local server for `python tests/service-browser.py`.
