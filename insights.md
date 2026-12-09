# Insight register

Data: seven CFPB Consumer Complaint Database exports, 1 Jan to 31 Aug 2026, merged: 4,851,531 rows.
Slice (preparation step): Product in (Credit card; Checking or savings account; Money transfer, virtual currency, or money service) = 151,136 rows; minus Experian, Equifax, TransUnion = 147,377 rows.
"Closed" = Company response to consumer is one of: Closed with explanation, Closed with monetary relief, Closed with non-monetary relief.
Labels: observed (in the data), inferred (my conclusion).

## 1. The whole file hides how payments-type complaints end (a total that misleads)
- Question: What does the full file say about how complaints end, compared with my slice?
- Answer: Credit reporting is 4,405,605 of 4,851,531 rows (90.8%). Across all closed complaints, monetary relief is 0.5% and any relief 30.2%. In my slice, monetary relief is 13.8% and any relief 20.8%.
- Denominator caution: The whole-file figures and selected-slice figures describe different populations. The percentages should not be compared as if they refer to the same group.
- File and filter:  All seven files; the selected slice uses the three specified products and excludes Experian, Equifax and TransUnion.
- Check: The script reports these figures. The credit-reporting count and the whole-file relief percentages still need an independent check.
- Label: observed, subject to the stated checks.
- What it changes: The selected slice is more relevant to the proposed payments-firm case than the full-file totals. Neither population should automatically be described as representative of a typical firm.

## 2. Most closed complaints in my slice end with an explanation only
- Question: How do closed complaints end in a payments-type slice?
- Answer: Of 138,911 closed complaints, 79.2% ended with an explanation only, 13.8% with monetary relief and 7.0% with non-monetary relief.
- File and filter: Selected slice; Company response to consumer is one of the three defined closed values.
- Check: Slice counts per file were reproduced in Excel (Checks 1 to 8). The response shares are currently supported by the script and should be independently checked if possible.
- Label: observed
- What it changes: The share of closed complaints receiving a recorded form of relief may be a more informative outcome measure than timeliness alone. An explanation-only response does not, by itself, prove that the complaint was mishandled or unresolved.

## 3. Timeliness looks near-perfect
- Question: Does the current timeliness measure reveal a problem with complaint outcomes?
- Answer: 98.8% of slice rows have Timely response? = Yes (1,744 No of 147,377).
- File and filter: slice; column Timely response?
- Check: Script only so far. To verify in Excel, filter the selected slice to Timely response? = No.
- Label: observed
- What it changes: Timeliness and relief measure different things. A timely response does not necessarily mean the customer received relief, and an explanation-only response does not establish that the customer was treated unfairly. Leadership should examine both measures rather than rely on timeliness alone.

## 4. The explanation-only share is relatively stable across eight months
- Question: Is the share changing over time?
- Answer: Monthly share of closed complaints with explanation only stays between 78.7% and 80.2% from January to August 2026.
- File and filter: slice, grouped by month of Date received; closed complaints only.
- Check: script only so far.
- Label: observed
- What it changes: The explanation-only share showed little variation across the eight months examined. This does not establish whether complaints were reopened, because the dataset has no reopening field. My original Hunch therefore has a verdict of “Can't tell” on that question.

## 5. Companies differ widely in how they close complaints
- Question: Do companies close complaints the same way?
- Answer: Among 86 companies with 100 or more closed complaints, the explanation-only share ranges from 38.7% to 100%, with a median of 91.7%. Of these companies, 47 have a rate of at least 90%, while 7 have a rate of 60% or below. Of 672 companies with closed complaints, 279 have fewer than three closed complaints and are hidden from the company-level comparison.
- File and filter: slice, closed complaints, grouped by Company.
- Check: Script only so far. To verify in Excel, select one company and compare its closed-complaint count with its explanation-only count.
- Label: observed
- What it changes: The variation supports investigating differences in complaint-handling practices. It does not, on its own, prove that organisational culture caused the differences or that a higher explanation-only rate means poorer treatment. Complaint mix and other factors may also matter.

## 6. Recent months have more complaints still in progress.
- Question: Are recent months comparable?
- Answer: The selected slice contains 1,725 in-progress rows for July and 6,149 for August, with very few in-progress rows in earlier months.
- File and filter: slice; Company response to consumer = In progress, group by month.
- Check: script only so far.
- Label: observed
- What it changes: Recent months contain more complaints that have not yet been closed in the dataset. Comparing closure outcomes using closed complaints as the denominator helps avoid mixing unresolved cases into the closure-outcome percentages. The data does not prove that the larger in-progress counts are the only reason recent monthly figures differ.

 ## 7. Tag comparison: mutually exclusive groups checked

- Question: Do explanation-only outcomes differ across the tag groups?
- Answer: Among closed complaints, the explanation-only share was 77.4% for Older American only (10,125 complaints), 78.8% for Servicemember only (10,560), 77.2% for Both tags (2,229), and 79.4% for No tag (115,997).
- File and filter: Selected slice; closed complaints grouped into four mutually exclusive categories based on the Tags field.
- Check: The updated script reports 138,911 closed rows across the four groups, with zero rows outside them. The Older American and Servicemember tag totals overlap because 2,229 complaints carry both tags.
- Label: Observed, subject to checking the source tag definitions and calculations.
- What it changes: The explanation-only percentages are relatively close across the four groups. These figures do not establish that one group received better or worse treatment. Further evidence would be needed to assess differences in complaint handling or customer outcomes.
 

## Also noted: tag comparison requires verification
- Current reported figures: Older American = 77.3% explanation-only among 12,354 closed complaints; Servicemember = 78.5% among 12,789; No tag = 79.4% among 115,997.
- Check required: These reported group counts sum to more than the overall 138,911 closed complaints. Before interpreting the comparison, verify the by_tag calculation and determine whether the categories overlap or use different counting rules.
- Interpretation: Do not conclude that tagged customers received better or worse treatment until the grouping and denominators are confirmed.

## What the data cannot tell me
- There is no field for reopened complaints, repeat contact or AI use, so this dataset cannot directly test those questions.
- A complaint coded as closed with explanation is not proof that the problem remained unresolved. A complaint coded as closed with relief is not proof that the problem was fully solved. The codes record how the company closed the case, not what happened afterwards.
- Each complaint is analysed as a separate record. The available analysis does not link a complaint to later contact from the same person.
- Differences between companies do not establish why those differences exist. Further evidence would be needed to assess the influence of company culture, complaint type, customer characteristics or operational practices.
