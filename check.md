# Checks log

## Check 1: Block, Inc. count (Excel vs script)
- Date: [06/12/2025]
- File: CCDB_Export_15_January_2026_through_February_2026.csv
- Filters: Product in (Credit card; Checking or savings account; Money transfer, virtual currency, or money service); Company = Block, Inc.; Company response to consumer = Closed with explanation
- Script result: 2,340
- My Excel result: 2,340
- Match: yes
- Note: without the Product filter I got 2,584, because it includes other products.

## Check 2: March three-product count (Excel vs script)
- Date: [06/12/2025]
- File: CCDB_Export_16_March_2026.csv
- Filter: Product in (same three values)
- Script result: 19,543
- My Excel result: 19,543 of 614,945
- Match: yes
- Note: first attempt gave 6,980; redone after clearing all filters.

## Check 3: January to February total (Excel vs script)
- Script: 37,636. Excel: 37,637. Difference of one, cause not yet found.
