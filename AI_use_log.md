# AI-use log: The Leadership Case, Built (H9LOCHFFT)

Tools used: Claude (claude.ai chat, with web search and a code environment), ChatGPT (one review session, summary in ai-log/ai.log), Excel (my own checks).
This log records the consequential steps: what the AI did, how I checked it, and whether I accepted, corrected or qualified the result. The full Claude conversation is in ai-log/ (share link and pasted copy). Dates come from my commit history where I could confirm them.

|#|Date|What the AI did|How I checked it|Outcome|
|-|-|-|-|-|
|1|6 Dec|Claude summarised the CA1, CA2 and Final Project briefs and set out a day-by-day plan to 17 December.|Read against the three briefs.|Accepted|
|2|6 Dec|Claude suggested the CFPB Consumer Complaint Database and searched for its licence. It found no formal licence: the CFPB says the data is freely available to use, and Data.gov lists "No license information was provided".|I opened the CFPB page myself for the licence wording.|Accepted, with the licence wording qualified|
|3|6 Dec|Claude loaded the seven monthly exports in its own code environment, merged them, applied the three-product filter, wrote analysis.py and produced summary.json.|I reproduced the three-product count of every file in Excel (Checks 1 to 8) and one month's closed and explanation-only counts (Check 9). The merged total equals the sum of the parts. A second script (check\_independent.py, csv module only) reproduced the headline (Check 10).|Accepted after checks|
|4|6 Dec|Claude flagged that the whole file is 90.8% credit reporting, which would mislead a payments-firm analysis.|Counted the share in the data.|Accepted: I used a three-product slice|
|5|6 Dec|Claude suggested excluding Experian, Equifax and TransUnion. I asked why before agreeing.|The name match picks up exactly three companies; the headline is 78.9% with them and 79.2% without.|Accepted, with the sensitivity recorded|
|6|6 Dec|My first Excel count for March (6,980) did not match the script (19,543).|I cleared all filters and redid it; it matched. The earlier attempt was my filter error, not the script.|Script confirmed|
|7|6 to 9 Dec|My first Excel count for January to February (37,637) was one above the script (37,636).|Repeated it and got 37,636. I did not establish the cause of the first result.|Script confirmed, cause unknown|
|8|6 Dec|Claude pointed out that August looked different only because about a third of its complaints were still in progress.|Counted in-progress rows by month.|Accepted: shares use closed complaints as the denominator|
|9|after 9 Dec|Claude first described my hunch as "not supported" by the data. My lecturer's feedback said the honest verdict is "Can't tell", because the data has no reopening or AI field.|Compared against the lecturer's feedback and the data fields.|Corrected: verdict is Can't tell|
|10|9 Dec|ChatGPT reviewed summary.json and analysis.py and raised four questions (timely denominator, tag groups, duplicate IDs, bureau name match).|I checked them against the data: no duplicate IDs; the name match removes exactly three companies; 8,466 non-closed rows = 8,055 in progress + 411 untimely responses. I corrected the tag groups to be mutually exclusive and rewrote the timeliness label.|Partly accepted; two points corrected|
|11|12 Dec|Claude found that landing-page claim 2 described the 98.8% as covering the closed complaints, when it covers all 147,377 complaints.|Compared with summary.json and source note 2.|Corrected|
|12|12 Dec|Claude found that the channel figures in people.md were not produced by analysis.py, and added them to the code.|Reran the code; every earlier field was unchanged and the four channels sum to 138,911.|Corrected|
|13|7 Dec|Claude pulled candidate complaint narratives.|I chose Complaint ID 23426680, quoted it exactly and labelled my reading of their need as inferred.|Accepted, my choice|
|14|7 Dec|Claude searched for a published case and read the CFPB's consent order against Block, Inc.|I read the paragraphs cited (26, 27, 47, 20, 109) in the order itself.|Accepted after reading|
|15|Dec|Claude suggested theories. I chose from my lecturer's list. Claude's reference list was corrected, and a source I had not been given (Campbell, 1979) was removed.|Checked against my course sources.|Corrected|
|16|Dec|Claude wrote app.html, index.html and the test questions.|I wrote my expected answers before testing and ran the tests on the live link. The row 6 wording problem is recorded in tests.md.|Accepted after testing|
|17|12 to 13 Dec|Claude drafted the board memo.|I edited it against summary.json and my other files.|Accepted with edits|

My hunch (hunch.md), my journal and my closing audit are in my own words, without AI.

