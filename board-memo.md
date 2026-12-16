# Board memo: how we report complaint handling

To: the board. From: Head of Customer Operations, a typical mid-sized payments firm (fictitious; the complaint data is real public US data, not our own).

**Recommendation: keep "answered on time" as an operational measure, but stop using it as our only headline. Report the share of closed complaints that end in relief beside it, and review the closures that end with an explanation only.**

## Why

Across the 147,377 complaints about credit cards, bank accounts and money transfers in the CFPB Consumer Complaint Database (January to August 2026), 98.8% were recorded as answered on time, yet of the 138,911 that were closed, 79.2% ended with an explanation only and 20.8% with any relief. A timeliness-only headline cannot see that gap. It stayed this way every month (78.7% to 80.2%), and among 86 companies with at least 100 closed complaints the explanation-only share ran from 38.7% to 100%, so "closed" does not mean the same thing everywhere. An explanation-only closure is not always a poor outcome, and the data cannot say which ones were. The source is summary.json, built by analysis.py from the seven monthly files.

## Three actions

1. **Add the relief share to the weekly dashboard, next to timeliness.** Owner: Head of Customer Operations, with the reporting analyst. First 30 days: define "relief" from our response codes, backfill eight months, show closed and in-progress complaints separately, and publish the first report with a product split.
2. **Review a sample of explanation-only closures each month.** Owner: complaints quality lead, who does not handle the cases. First 30 days: agree the review questions (was a reason given, and was the customer's request addressed), review a first sample, and report patterns by team, never by person.
3. **Start recording reopened cases and repeat contact.** Owner: Head of Customer Operations, with the product team. First 30 days: specify the two fields, add them to the case system and begin logging. The public data has neither, so today we cannot test whether closed cases come back.

## What to measure, and why it should not fail the same way

Measure the relief share and, once logged, the reopened and repeat-contact rate, alongside timeliness. Timeliness on its own is incomplete, because it is easy to meet without helping the customer. Relief share can fail the same way if staff grant token relief to hit a number, which is why it is paired with the monthly review and the repeat-contact rate. No single figure is safe on its own.

## A request I changed

One complainant (ID 23426680) wrote: "I simply want to withdraw my funds", and says they were never told which rule they broke. I will not use this memo to decide that individual case, because I cannot tell from the data whether the account was closed correctly. I changed the request into what a policy can do: the review in action 2 asks whether a reason was given, and a concern route lets customers say how their case was closed and see it logged with a date and status. That route is a demonstration, stored in the browser only, and I have not tested it with real customers.

## Main risk

This case rests on public US complaint data, not our own records, and a flat explanation-only share does not show that complaints were reopened. We may build reporting around a pattern that looks different in our own cases.

## The finding that would reverse this

If our own case records show that explanation-only closures are no more likely to produce reopened cases or repeat contact than closures with relief, I would drop the relief share as a headline and keep timeliness.
