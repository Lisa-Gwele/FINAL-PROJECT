# Dataset record and preparation steps

## The dataset
- Name: Consumer Complaint Database, narratives archive (monthly exports)
- Publisher: US Consumer Financial Protection Bureau (CFPB), a federal regulator
- Link: https://www.consumerfinance.gov/foia-requests/foia-electronic-reading-room/cfpb-consumer-complaint-database-narratives-archive/
- Licence: no formal licence is stated. The CFPB says the complaint data it publishes is freely available to use, analyze and build on (consumerfinance.gov/data-research/consumer-complaints/, checked 6 December 2026). Data.gov lists "No license information was provided".
- Type: open data (real complaints made by consumers). The firm in my story is typical and fictitious; the data is not synthetic.
- Downloaded: 6 December 2026 (seven monthly files; the first copies of April, May, June and July were damaged and downloaded again) [confirm the dates from your downloads folder]
- Size: 4,851,531 rows and 16 columns (main table)

| File | Rows | Dates received |
|---|---|---|
| CCDB_Export_15_January_2026_through_February_2026.csv | 1,038,383 | 1 Jan to 28 Feb 2026 |
| CCDB_Export_16_March_2026.csv | 614,945 | 1 to 31 Mar 2026 |
| CCDB_Export_17_April_2026.csv | 618,293 | 1 to 30 Apr 2026 |
| CCDB_Export_18_May_2026.csv | 619,940 | 1 to 31 May 2026 |
| CCDB_Export_19_June_2026.csv | 620,794 | 1 to 30 Jun 2026 |
| CCDB_Export_20_July_2026.csv | 672,036 | 1 to 31 Jul 2026 |
| CCDB_Export_21_August_2026.csv | 667,140 | 1 to 31 Aug 2026 |
| **Total** | **4,851,531** | |

## Data dictionary (the 16 columns)
| Column | What it holds | Used? |
|---|---|---|
| Date received | Date the CFPB received the complaint | Yes (month) |
| Product | The financial product complained about | Yes (filter) |
| Sub-product | A finer product category | No |
| Issue | The main problem the consumer reports | No |
| Sub-issue | A finer issue category | No |
| Consumer complaint narrative | The consumer's own written account, where they agreed to publish it | One quotation only (Complaint ID 23426680) |
| Company public response | An optional public statement by the company | No |
| Company | The company complained about | Yes (filter; groups hidden under three) |
| State | US state | No |
| ZIP code | Partial ZIP code | No |
| Tags | Older American or Servicemember flags | Yes |
| Submitted via | How the complaint reached the CFPB | Yes |
| Date sent to company | Date the CFPB forwarded the complaint | No |
| Company response to consumer | How the company closed the complaint | Yes (main outcome) |
| Timely response? | Whether the company responded in time | Yes |
| Complaint ID | Unique record number | Yes (duplicate check) |

The file has no field for reopened complaints, repeat contact or AI use.

## Preparation steps, with counts before and after
| Step | Rows before | Rows after | Why |
|---|---|---|---|
| 1. Stack the seven files (headers identical; no duplicate Complaint IDs) | 4,851,531 (sum of files) | 4,851,531 | One table |
| 2. Keep three products: Credit card; Checking or savings account; Money transfer, virtual currency, or money service | 4,851,531 | 151,136 | The whole file is 90.8% credit reporting, which does not describe a payments firm |
| 3. Remove three credit bureaus by company name (TransUnion 1,332; Experian 1,315; Equifax 1,112) | 151,136 | 147,377 | Bureaus are not payments firms. The headline is 78.9% with them and 79.2% without |
| 4. Closed complaints only for outcome shares (explanation, monetary relief, non-monetary relief) | 147,377 | 138,911 | 8,466 rows are not closed: 8,055 in progress and 411 untimely responses |

Timeliness (98.8%) uses all 147,377 rows. Outcome shares use the 138,911 closed complaints. Code: analysis.py writes summary.json; check_independent.py recomputes the headline by a second method.
