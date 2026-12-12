# Checks log

## Check 1: Block, Inc. count (Excel vs script)
- Date: 6 December 2026
- File: CCDB_Export_15_January_2026_through_February_2026.csv
- Filters: Product in (Credit card; Checking or savings account; Money transfer, virtual currency, or money service); Company = Block, Inc.; Company response to consumer = Closed with explanation
- Script result: 2,340
- My Excel result: 2,340
- Match: yes
- Note: without the Product filter I got 2,584, because it includes other products.

## Check 2: March three-product count (Excel vs script)
- Date: 6 December 2026
- File: CCDB_Export_16_March_2026.csv
- Filter: Product in (same three values)
- Script result: 19,543
- My Excel result: 19,543 of 614,945
- Match: yes
- Note: first attempt gave 6,980; redone after clearing all filters.

## Check 3: January to February three-product count (Excel vs script)
- Date: 9 December 2026 (repeat of an earlier check)
- File: CCDB_Export_15_January_2026_through_February_2026.csv
- Filter: Product in (Credit card; Checking or savings account; Money transfer, virtual currency, or money service)
- Script result: 37,636
- My Excel result: 37,636
- Match: yes
- Note: my first Excel attempt gave 37,637, a difference of one. I repeated the check and got 37,636, matching the script. I did not establish what caused the first result.

## Check 4: April three-product count (Excel vs script)
- Date: 6 December 2026
- File: CCDB_Export_17_April_2026.csv (downloaded again after the first copy was damaged)
- Filter: same three Product values
- Script result: 19,360 of 618,293 rows
- My Excel result: 19,360
- Match: yes

## Check 5: May three-product count (Excel vs script)
- Date: 6 December 2026
- File: CCDB_Export_18_May_2026.csv (downloaded again after the first copy was damaged)
- Filter: Product in (Credit card; Checking or savings account; Money transfer, virtual currency, or money service)
- Script result: 18,331 of 619,940 rows
- My Excel result: 18,331
- Match: yes

## Check 6: June three-product count (Excel vs script)
- Date: 6 December 2026
- File: CCDB_Export_19_June_2026.csv (downloaded again after the first copy was damaged)
- Filter: same three Product values
- Script result: 18,161 of 620,794 rows
- My Excel result: 18,161
- Match: yes

## Check 7: July three-product count (Excel vs script)
- Date: 6 December 2026
- File: CCDB_Export_20_July_2026.csv (downloaded again after the first copy was damaged)
- Filter: same three Product values
- Script result: 19,464 of 672,036 rows
- My Excel result: 19,464
- Match: yes

## Check 8: August three-product count (Excel vs script)
- Date: 6 December 2026
- File: CCDB_Export_21_August_2026.csv
- Filter: same three Product values
- Script result: 18,641 of 667,140 rows
- My Excel result: 18,641
- Match: yes

## Merge check
- Seven files stacked: January to February, March, April, May, June, July, August 2026.
- Sum of the files' row counts: 4,851,531. Rows in the merged table: 4,851,531.
- Headers identical across all files. No duplicate Complaint IDs within or across files.
- Three-product slice across all files: 151,136 rows.

## Preparation step
Three-product slice, 151,136 rows. Excluded Company = TRANSUNION INTERMEDIATE HOLDINGS, INC. (1,332), Experian Information Solutions Inc. (1,315), EQUIFAX, INC. (1,112). Rows after: 147,377. Reason: credit bureaus are not payments firms. Sensitivity: explanation-only share of closed complaints is 78.9% with them and 79.2% without.

## Check 9: March closed complaints, bureaus excluded (Excel vs page)
- Date: 6 December 2026
- File: CCDB_Export_16_March_2026.csv
- Filters: Product in (Credit card; Checking or savings account; Money transfer, virtual currency, or money service); Company response to consumer in (Closed with explanation; Closed with monetary relief; Closed with non-monetary relief); then Company containing experian, equifax or transunion counted separately and subtracted.
- Excel working:
  - Closed complaints in the three products: 19,507
  - Bureaus counted separately: Experian 134, Equifax 100, TransUnion 138 (total 372)
  - Closed complaints, bureaus excluded: 19,507 - 372 = 19,135
  - Closed with explanation, three products: 15,515; bureaus among them: 132 + 64 + 81 = 277
  - Closed with explanation, bureaus excluded: 15,515 - 277 = 15,238
  - Share ending in explanation only: 15,238 / 19,135 = 79.6%
- Page (app.html, month table, March 2026): 19,135 closed, 79.6% explanation only
- Match: yes

## Check 10: Independent recomputation of the headline (second method)
- Date: 12 December 2026
- File: check_independent.py (Python csv module only, no pandas; separate logic from analysis.py)
- Run on: the seven CCDB exports
- Output: rows 4,851,531; three-product rows 151,136; bureau rows removed 3,759; rows after 147,377; closed 138,911; explanation only 79.2%; monetary relief 13.8%; non-monetary relief 7.0%; any relief 20.8%; timely 98.8% of slice rows
- Compared with summary.json: all match
