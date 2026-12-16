# Data sources

The notebook queries FDIC BankFind for the banking inputs. The financial records come through BankFind’s Call Report-derived financials endpoint. The original source-lineage receipt lists individual request URLs and SHA-256 hashes. [Recorded source lineage](../results/metadata/source_lineage.csv).

| Source | Role | Official access |
| --- | --- | --- |
| FDIC BankFind financials | Quarterly Call Report-derived financial fields, 2001Q1–2025Q4. The archived run includes forms 031, 041, and 051. | [BankFind API documentation](https://api.fdic.gov/banks/docs/) · [Financial field schema](https://api.fdic.gov/banks/docs/risview_properties.yaml) |
| FDIC BankFind institutions | Institution identifiers, charter linkage, insurance start and end dates. | [Institution search](https://banks.data.fdic.gov/bankfind-suite/bankfind) |
| FDIC failures and structure history | Failure dates and resolution labels, plus non-failure mergers and successor charters. API endpoints `failures` and `history`. | [Failures and Assistance](https://banks.data.fdic.gov/bankfind-suite/failures) · [Structure Changes](https://banks.data.fdic.gov/bankfind-suite/oscr) |
| FDIC Summary of Deposits | Annual branch locations and deposit amounts for 2000–2025. API endpoint `sod`. | [Summary of Deposits](https://banks.data.fdic.gov/bankfind-suite/SOD) · [Bulk downloads](https://banks.data.fdic.gov/bankfind-suite/bulkData/bulkDataDownload) · [Amendment history](https://banks.data.fdic.gov/bankfind-suite/help?helpTopic=summary-of-deposits-data-amendments) |
| U.S. Census Bureau | Fixed 2010 county population weights and legacy geographic checks. | [County population file](https://www2.census.gov/geo/docs/reference/cenpop2010/county/CenPop2010_Mean_CO.txt) · [2010 county boundary ZIP](https://www2.census.gov/geo/tiger/GENZ2010/gz_2010_us_050_00_500k.zip) · [Census geocoder](https://geocoding.geo.census.gov/) |

The archived run uses a 45-day quarter-end reporting lag, an eight-quarter input history and an end-of-2013 cutoff for the frozen forecast model. The reported failure-opportunity windows cover 2014–2019 and 2020–2025. Results involving alternative geographic weights or policy cooldowns are post-review sensitivities. [Run configuration](../results/metadata/run_config.json) · [Eligibility audit](../results/audit/failure_opportunities.csv).

Recorded branch deposits approximate a bank’s local footprint. Treat them as office-level accounting amounts. The outcome files quantify coverage of reported exposure and failure events. Service disruptions, deposit losses, and the effects of supervisory action require separate evidence.
