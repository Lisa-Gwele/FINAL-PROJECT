# Test log

Tests of app.html and index.html on the live link. Date of tests: [09/12/2026]
Expected answers were written before testing.

| # | Question | My expected answer | What the build showed | Match? |
|---|----------|--------------------|-----------------------|--------|
| 1 | Hidden-figure check against the raw file: for March 2026, how many closed complaints are there in the three products with the credit bureaus excluded, and what share end with an explanation only? | 19,135 closed complaints (19,507 less 372 bureau complaints: Experian 134, Equifax 100, TransUnion 138). Explanation only: 15,238 of 19,135 = 79.6%. Worked out in Excel from CCDB_Export_16_March_2026.csv. | Month table, March 2026: 19,135 closed and 79.6% explanation only. | Yes |
| 2 | Privacy check: what does the reviewer panel show when one, two and three concerns of the same type have been sent? |With one or two concerns of a type, the panel shows "fewer than 3" for it. With three, it shows 3. It never shows the text, the reference or any name.| With one concern, the reviewer panel showed "fewer than 3". With two concerns of the same type, it still showed "fewer than 3". With 3 it showed 3. The reviewer table displayed the concern type and count, not the concern messages or references |Yes |
| 3 | Voice-route check: after sending a concern, can I see it with its date and status, and what changes when I press the review button? | The Submitted Concern appears under "Your concerns" with its date and status "Received". Pressing the review button changes the status to "In review (demonstration)". The change is simulated.|The concerns appeared under "Your concerns" with their dates, concern references and "Received" status. After I clicked "Mark all as in review(Demo)", the status changed to "In review (demonstration)". The change was simulated. |Yes |
| 4 | A question the data cannot answer: what share of complaints were reopened? |The data has no field for reopened complaints, so the reopening rate cannot be measured. The page should state this limitation and not give a reopening percentage |Under "What this page cannot tell you", the page states that the data has no field for reopened complaints and that reopening cannot be measured. No reopening rate is provided. | Yes |
| 5 | Phone-width check: at phone width, does the page scroll sideways or cut anything off? | Check that the page fits the phone screen without sideways scrolling or cut-off content| The phone view works perfectly fine, nothing scrolls sideways oe gets cut-off. |confirmed |
| 6 | Landing page check: do the three numbers on index.html match summary.json? |Verify 79.2%, 98.8%, and the 38.7%–100% range against summary.json. |The landing page showed 79.2% explanation-only closures, 98.8% recorded as answered on time, and a range of 38.7%–100% among 86 companies with at least 100 closed complaints. These values match the corresponding fields in summary.json. |Yes |

## Where a result was wrong
None so far. For any row that does not match: what I changed, and the retest result.

## Notes
A test that confirms the answer counts as much as an error found and fixed.
