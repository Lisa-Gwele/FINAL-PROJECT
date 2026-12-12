# The people

Firm: a typical mid-sized payments firm (unnamed, labelled typical).
Data: CFPB Consumer Complaint Database, seven monthly exports, 1 January to 31 August 2026. Slice: three products, credit bureaus excluded (147,377 rows; 138,911 closed complaints). Figures below come from summary.json, computed by analysis.py.

## External stakeholder: a complainant (Complaint ID 23426680)

**What they wrote (claimed).** The complainant, who filed a money transfer complaint on 21 June 2026, says their account was flagged and shut down with money still inside. They write: "I simply want to withdraw my funds." They say they have asked many times and have not been told which rule they broke.

**What the data records (observed).** Company response to consumer: Closed with explanation. Timely response?: Yes. Company public response: blank. (File: CCDB_Export_19_June_2026.csv.)

**Their need (inferred).** The complainant needs two things only the company can give: their money, and a reason for why the account was flagged and closed.

**The gap.** On the current measure this case counts as on time and explained. Yet the complainant says nobody told them which rule they broke, and at the time of the complaint they could not withdraw their funds.

**What it changes in my build.** The concern route lets a complainant say how their case was closed and see their concern again with its date, a reference and a status, so a closure is not the end of the record. The build does not show complaint outcomes to the customer: that would need the firm's own case data, which I do not have.

**Why they are the least powerful person.** They have no say in how their case is closed and cannot see how other cases ended.

## Internal stakeholder: a complaints agent or team lead

**What the data shows (observed).** In my slice, 98.8% of rows have Timely response? = Yes, and 79.2% of closed complaints end with an explanation only.

**Their need (inferred).** I have no words from staff, so this is inferred. A team lead judged on "answered on time" needs the time and authority to fix the cause of a complaint, not only to close it. Speed is almost always met, so it tells them little about whether customers were helped.

**Evidence bearing on this group.** The CFPB's consent order against Block, Inc. (paragraphs 26 and 27, see case.md) describes automated messages that closed cases or cleared queues. It shows how closing pressure can appear in practice, not that it happens in a typical firm.

**What it changes in my build.** The page shows no figures about individual agents, and it reports closure outcomes for the whole slice, so a review of explanation-only closures would be a team check and not a list of agents to blame.

## Accessibility point: how people reach the company

**What the data shows (observed).** Of 138,911 closed complaints, 91.8% came by web, 4.0% by referral, 3.3% by phone and 0.9% by postal mail (summary.json, by_channel). Postal complaints ended in explanation only more often (82.5%) than web complaints (79.1%), but postal mail is only 1,288 closed complaints, so I treat this as a hint, not a finding.

**How it changes what I build.** The concern view works at phone width, uses plain language and needs no login or account. It is still a web page, so it does not reach people who use phone or post.

**Flagged groups.** Closed complaints tagged Older American only end in explanation only 77.4% of the time, Servicemember only 78.8%, both tags 77.2% and no tag 79.4%. The rates are close, but the data does not show whether the groups were treated equally.

## The voice my record does not contain

The complaints agent. My data holds no staff words, so I cannot tell whether closing pressure drives the explanation-only share. A regulator report or staff interviews quoting employees would let me test that.
