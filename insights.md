# Insight register

Data: seven CFPB Consumer Complaint Database exports, 1 Jan to 31 Aug 2026, merged: 4,851,531 rows.
Slice (preparation step): Product in (Credit card; Checking or savings account; Money transfer, virtual currency, or money service) = 151,136 rows; minus Experian, Equifax, TransUnion = 147,377 rows.
"Closed" = Company response to consumer is one of: Closed with explanation, Closed with monetary relief, Closed with non-monetary relief.
Labels: observed (in the data), inferred (my conclusion).

## 1. The whole file hides how payments-type complaints end (a total that misleads)
- Question: What does the full file say about how complaints end, compared with my slice?
- Answer: Credit reporting is 4,405,605 of 4,851,531 rows (90.8%). Across all closed complaints, monetary relief is 0.5% and any relief 30.2%. In my slice, monetary relief is 13.8% and any relief 20.8%.
- File and filter: all seven files; Product = Credit reporting or other personal consumer reports; then slice filter above.
- Check: script only so far. To do in Excel: filter one file to the credit reporting product and compare the count.
- Label: observed
- What it changes: I must use the slice for a payments firm, and the totals can't be quoted as "typical".

## 2. Most closed complaints in my slice end with an explanation only
- Question: How do closed complaints end in a payments-type slice?
- Answer: 79.2% explanation only, 13.8% monetary relief, 7.0% non-monetary relief (138,911 closed complaints).
- File and filter: slice above; Company response to consumer in the three closed values.
- Check: slice counts per file reproduced in Excel (Checks 1 to 8); the response shares are script only.
- Label: observed
- What it changes: supports changing the headline measure to the share ending in relief.

## 3. Timeliness looks near-perfect
- Question: Does the current measure flag a problem?
- Answer: 98.8% of slice rows have Timely response? = Yes (1,744 No of 147,377).
- File and filter: slice; column Timely response?
- Check: script only. To do in Excel: filter that column to No within the slice.
- Label: observed
- What it changes: "answered on time" shows nothing wrong while about four in five closures give no relief.

## 4. The explanation-only share is flat over eight months (only scale shows this)
- Question: Is the share changing over time?
- Answer: Monthly share of closed complaints with explanation only stays between 78.7% and 80.2% from January to August.
- File and filter: slice, grouped by month of Date received; closed complaints only.
- Check: script only.
- Label: observed
- What it changes: The explanation-only share stayed between 78.7% and 80.2% across the eight months examined, so this measure showed little variation. It cannot establish whether complaints were reopened because the dataset has no reopening field. My original Hunch therefore has a verdict of “Can't tell.”

## 5. Companies differ widely in how they close complaints
- Question: Do companies close complaints the same way?
- Answer: Among 86 companies with 100 or more closed complaints, the explanation-only share runs from 38.7% to 100%, median 91.7%. 47 are at 90% or above and 7 at 60% or below. 279 of 672 companies have fewer than three closed complaints and are hidden.
- File and filter: slice, closed complaints, grouped by Company.
- Check: script only. To do in Excel: one company's closed count and explanation count.
- Label: observed
- What it changes: closing practice varies enormously, so "closed" does not mean the same thing across firms.

## 6. Recent months look different only because complaints are still open
- Question: Are recent months comparable?
- Answer: In progress rows: 1,725 in July and 6,149 in August (bureaus excluded), near zero before May.
- File and filter: slice; Company response to consumer = In progress, by month.
- Check: script only.
- Label: observed
- What it changes: the explanation-only share must use closed complaints as the denominator, or recent months mislead.

## Also noted (no difference found)
- Older American (77.3%) and Servicemember (78.5%) closed complaints end in explanation only at about the same rate as untagged (79.4%). The tags are a flag, not evidence of better or worse treatment.

## What the data cannot tell me
- No field for reopened complaints, repeat contact or AI use, so my hunch cannot be tested with this data.
- A closure coded explanation only is not proof that a problem went unresolved, and a closure with relief is not proof that it was solved. The codes record how the company closed the case, not what happened afterwards.
- Each complaint stands alone, with no link to later contact from the same person.
