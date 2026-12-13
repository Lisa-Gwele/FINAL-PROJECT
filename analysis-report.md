# Analysis report: how closed complaints end

Firm: a typical, unnamed, mid-sized payments firm (fictitious). Seat: Head of Customer Operations. Data: real public US complaints, not the firm's own records.

## 1. Hunch and question

My hunch, committed before I opened the data and not edited since:

> Throughout our exercises in class and the work we've already done, I've learned that when a company closes a complaint it does not necessarily mean complaint resolution. And where more complaints were closed than before after the introduction of AI handling complaints, yet there was a higher reopening it showed that there numbers only looked good on dashboard but not as effective as the numbers showed. This has taught me also that Ai needs human in the loop and where human isn't doing the work effectively, it causes the a backlog. If I am right, i would expect closure numbers to look goo while real resolution is worse.

My question: should complaint handling be judged by timeliness alone, or should leadership also report how complaints end?

## 2. What the data shows

I used seven monthly exports of the CFPB Consumer Complaint Database (1 January to 31 August 2026), 4,851,531 rows. The whole file is 90.8% credit reporting, which describes the credit bureaus, not a payments firm, so I kept three products (credit card, checking or savings account, money transfer or virtual currency, 151,136 rows) and removed Experian, Equifax and TransUnion (3,759 rows). That leaves 147,377 rows, of which 138,911 are closed complaints. The headline is 78.9% explanation only with the bureaus and 79.2% without, so that choice does not drive the result.

**Timeliness looks near-perfect.** 98.8% of the 147,377 rows have Timely response? = Yes (observed). The CFPB reports that companies answer more than 99% of complaints on time, and I tested that: the claim holds for my whole file (99.57%) but not for my slice (98.82%).

**Most closures give no recorded relief.** Of 138,911 closed complaints, 79.2% ended with an explanation only, 13.8% with monetary relief and 7.0% with non-monetary relief (observed). The same file with credit reporting left in shows 0.5% monetary relief, so the whole-file total would have misled me.

**The share is flat.** Across eight months the explanation-only share stays between 78.7% and 80.2%. Only scale shows this. My assistant first described it as "rising a little each month" after four months. I tested that against all eight and it does not hold.

**Companies differ.** Among 86 companies with at least 100 closed complaints, the explanation-only share runs from 38.7% to 100%, with a median of 91.7%. This shows that "closed" does not mean the same thing everywhere. It does not show why.

**Recent months are incomplete.** In July 1,725 complaints were still in progress and in August 6,149, against very few earlier. Shares therefore use closed complaints as the denominator.

**Flagged groups.** Older American only 77.4%, Servicemember only 78.8%, both tags 77.2% and no tag 79.4% end in explanation only. The rates are close, but that does not show equal treatment.

### Is explanation-only a defensible proxy for reopening?

No, and I drop that reading. The response code records how the company closed the case, not what happened afterwards. An explanation-only closure can be a fair outcome, and a closure with relief can still come back. Reopening needs a link between a closed case and later contact from the same person, and each complaint in my file stands alone. The data also has no reopening field and no AI field. My hunch was therefore not tested, and my verdict is **Can't tell**. The flat share shows only that this measure did not move.

What the codes do show is how closures split between explanation only and relief, and that timeliness alone cannot see that split. My recommendation rests on that, not on reopening.

## 3. The theory lens

**Classical against contemporary leadership.** Taylor (1911) explains how my firm's headline arose: set a standard, measure output, reward it. "Answered on time" is that logic, and it works. But it treats the measure as the goal. Kotter (1990) separates management, which controls complexity, from leadership, which sets direction and aligns people. The data shows control without direction: timeliness is nearly perfect while 79.2% of closed complaints end without relief. I judge Kotter the better explanation of the problem and Taylor the better explanation of how it arose. Both are inferences about a typical firm, not observations of one.

**Culture.** In Schein's terms (Schein and Schein 2017) the artefact is the dashboard of closed and on-time cases, the espoused value is customer service, and the assumption underneath, which I infer, is that closed means done.

**Exit, voice and loyalty.** Hirschman (1970) describes customers who leave, speak up or stay. A customer whose money is held in an account cannot easily leave, so a complaint is their only voice. A complaint record shows that voice was handled, not that anything changed. This shaped my build: the concern route lets a complainant see their concern again with a date and a status, and the decision view makes the relief share visible so voice becomes a number leadership can see.

**The missing voice.** My data holds no staff words. Organisational silence (Morrison and Milliken 2000) and psychological safety (Edmondson 1999) suggest staff may hold back concerns where the measure rewards closing, but I cannot test that.

## 4. The people

**The complainant (Complaint ID 23426680).** They say their account was flagged and closed with money inside, and write: "I simply want to withdraw my funds." They say they asked many times and were not told which rule they broke (claimed). The data records the case as Closed with explanation and timely (observed). My reading of their need, which is inferred, is that they need their money and a reason. They are the least powerful person because they cannot see how their case was closed or how others fared. I did not decide their case, since the data cannot show whether the closure was right. I changed the request into policy: a review of explanation-only closures, and a concern route.

**The complaints agent.** No staff words are in my record, so their need is inferred: time and authority to fix the cause, not only to close the case. The Block order below bears on this group.

**Accessibility.** 91.8% of closed complaints came by web, 4.0% by referral, 3.3% by phone and 0.9% by post. Postal complaints ended in explanation only more often (82.5% against 79.1% on the web), but that is only 1,288 complaints, so I treat it as a hint. The concern view works at phone width, uses plain language and needs no login, but it is a web page and does not reach phone or postal users.

## 5. The published case: Block, Inc. (Cash App)

In January 2025 the CFPB issued a consent order against Block, Inc. (File No. 2025-CFPB-0001), with a $55 million penalty and up to $120 million in redress. Block agreed to it without admitting or denying the findings (¶2).

My claim: Cash App's complaint and dispute processes allowed cases to be closed, or queues cleared, without fixing the customer's problem. The order supports it. Paragraph 26 (page 18) describes automated messages telling customers that nothing more could be done and the case would be closed, and calls these "prematurely closed cases". Customers then had to start again. Paragraph 27 describes bulk messages used to clear queues. Paragraph 47 describes a "win rate" for chargebacks, a measure of money not paid out. Paragraph 109 requires a committee including the Cash customer operations lead, to encourage escalation and problem-solving.

This implies that a closure count can reward clearing cases, and that regulators expect customer operations leadership to own resolution, which is my seat. It is the CFPB's finding about another firm. It does not show what my typical firm does, and I do not link it to the Block rows in my own data.

## 6. Competitive advantage

A payments firm sells trust. Barney (1986) argues that culture sustains advantage only if it is valuable, rare and hard to imitate. A culture that answers quickly is common, since timeliness is near 99% across the field, so it cannot distinguish a firm. A culture that resolves problems is rarer and harder to copy, because it needs different measures and different behaviour (inferred). Porter (1996) adds that strategy is a choice between trade-offs, and a firm that measures only speed has left that choice unmade. The Block order shows what leaving it unmade can cost. This argument rests on one case and one dataset, and it is not proof.

## 7. Recommendation, limits and what I would check

I recommend keeping "answered on time" as an operational measure, reporting the share of closed complaints that end in relief beside it, and reviewing explanation-only closures. I chose this over dropping timeliness because timeliness is incomplete, not wrong, and over doing nothing because it cannot see how complaints end.

Limits: the data is US complaints made to a regulator, not my firm's records, and it covers people who chose to complain. Explanation only is not proof of a poor outcome. The theories describe tendencies, not what happens inside my firm. Before acting I would check my own firm's case records for reopened cases and repeat contact, which the public data cannot show, and I would reverse the recommendation if explanation-only closures were no more likely to return than closures with relief.

## References

Barney, J. B. (1986). Organizational culture: can it be a source of sustained competitive advantage? *Academy of Management Review*, 11(3).
Edmondson, A. (1999). Psychological safety and learning behavior in work teams. *Administrative Science Quarterly*, 44(2).
Hirschman, A. O. (1970). *Exit, Voice, and Loyalty*. Harvard University Press.
Kotter, J. P. (1990). What leaders really do. *Harvard Business Review*, 68(3). [confirm against your course version]
Morrison, E. W. & Milliken, F. J. (2000). Organizational silence. *Academy of Management Review*, 25(4).
Porter, M. E. (1996). What is strategy? *Harvard Business Review*, 74(6).
Schein, E. H. & Schein, P. A. (2017). *Organizational Culture and Leadership* (5th ed.). Wiley. [use your edition]
Taylor, F. W. (1911). *The Principles of Scientific Management*. Harper & Brothers.
CFPB (2026). Consumer Response Annual Report 2025. CFPB (2025). *In the Matter of Block, Inc.*, Consent Order, File No. 2025-CFPB-0001.
