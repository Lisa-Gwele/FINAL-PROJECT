# Three claims tested against the data

## Claim 1 (regulator): companies respond on time to more than 99% of complaints
- Source: CFPB, Consumer Response Annual Report 2025 (March 2026), https://files.consumerfinance.gov/f/documents/cfpb_2025-cr-annual-report_2026-03.pdf [add the page number where I found it].
- Test: the Timely response? column, all seven files, Jan to Aug 2026.
- Result: whole file 4,830,462 Yes of 4,851,531 rows = 99.57% (21,069 No). My slice (three products, bureaus excluded): 147,377 rows, 1,744 No = 98.82%.
- Verdict: Holds for the whole file; does not hold for my payments-type slice.
- What it changes: timeliness in my slice is slightly lower than the regulator's overall figure, so the regulator's number should not be used as if it described payments-type products. It is still near-perfect, so the main point stands. Caveats: the report covers 2025 and my data is 2026, and my 98.8% counts in-progress rows.

## Claim 2 (an AI, Claude): the explanation-only share "is rising a little each month"
- Source: Claude, in conversation after four months of data (77.7%, 78.3%, 79.4%, 79.6% for January to April).
- Test: monthly share of closed complaints ending in explanation only, slice, all eight months (summary.json, by_month).
- Result: 79.2, 78.7, 79.6, 79.8, 78.7, 78.7, 78.8, 80.2 for January to August. It rose to April, fell back in May and June, and never moves more than 1.5 points.
- Verdict: Does not hold as a trend.
- What it changes: I dropped the "rising" reading. The share is flat, so it gives no evidence of change over time, and my hunch about changing rates cannot be tested with this data (verdict Can't tell).

## Claim 3 (an AI, ChatGPT): the bureau filter may remove companies other than the three bureaus
- Source: ChatGPT review of analysis.py (ai-log/ai.log): the filter removes any name containing Experian, Equifax or TransUnion, "not necessarily only the three bureaus".
- Test: list every company name matched by the pattern in all seven files.
- Result: exactly three names: TRANSUNION INTERMEDIATE HOLDINGS, INC. (1,332 rows in the slice), Experian Information Solutions Inc. (1,315), EQUIFAX, INC. (1,112): 3,759 rows, as in summary.json.
- Verdict: Does not hold in this data. The pattern is broad in principle, but it matches only the three bureaus here.
- What it changes: nothing in the figures. The check is a filter on the data; ChatGPT's concern was not treated as a check on its own.
