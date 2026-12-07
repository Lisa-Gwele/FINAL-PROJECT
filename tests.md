# Test log

Tests of app.html and index.html on the live link. Date of tests: [date]
Expected answers were written before testing.

| # | Question | My expected answer | What the build showed | Match? |
|---|----------|--------------------|-----------------------|--------|
| 1 | Hidden-figure check against the raw file: for March 2026, how many closed complaints are there in the three products with the credit bureaus excluded, and what share end with an explanation only? | 19,135 closed complaints (19,507 less 372 bureau complaints: Experian 134, Equifax 100, TransUnion 138). Explanation only: 15,238 of 19,135 = 79.6%. Worked out in Excel from CCDB_Export_16_March_2026.csv. | Month table, March 2026: 19,135 closed and 79.6% explanation only. | Yes |
| 2 | Privacy check: what does the reviewer panel show when one, two and three concerns of the same type have been sent? |With one or two concerns of a type, the panel shows "fewer than 3" for it. With three, it shows 3. It never shows the text, the reference or any name.  | |Yes |
| 3 | Voice-route check: after sending a concern, can I see it with its date and status, and what changes when I press the review button? | | | |
| 4 | A question the data cannot answer: what share of complaints were reopened? | | | |
| 5 | Phone-width check: at phone width, does the page scroll sideways or cut anything off? | | | |
| 6 | Landing page check: do the three numbers on index.html match summary.json? | | | |

## Where a result was wrong
None so far. For any row that does not match: what I changed, and the retest result.

## Notes
A test that confirms the answer counts as much as an error found and fixed.
