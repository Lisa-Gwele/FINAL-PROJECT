6 December — Understanding the hunch

Funny thing is just today I understand what the lecture always meant by "commit your hunch", just meant it save it to your GitHub repository and this will have a time stamp.
I had a great chat with Claude, and I shared the work we've done in CA1 and CA2 and now what is required by this project. And i was able to find data sets that was the best candidate for this project, suggestion was CFPB Consumer Complaints DataBase.
Before it could open it it told me to first commit my Hunch.
My struggle was how do i develop the hunch if i don't know what the is about. so i opened the data set and saw it was customer complaints, if they were resolved timely or not, the financial product, and i remembered what we've worked from the begining of our classes, so that where and how i got my hunch.
Although my hunch was written down on paper, I committed it with a few typos that I tried to fix with codes b4933d2 and 33d205e the intension was not to change the meaning but to correct the typos.

6–7 December — Testing assumptions

The struggle was also the corrupted files i had to redownload the, but eventually they opened. When i was checking if i was getting the same count as my AI I struggled with wrong count as my selected product were not ones selected by AI. I questioned its count and i saw that our product selection was not similar. 
my hunch did not stand, it is not supported as the data has no reopenings and no Ai field, so it was not tested directly. Now my decision sentence will have to definitely follow the data and not just the hunch.
Because we have established that 4 in 5 closed complaints end with an explanation and nothing else, and about 14% end with money back, additionally, Claude found that the timeliness look almost perfect so the story is: as the timeliness metric says "fine" and the outcome mix says most people get no remedy.
We have established that my decision, As Head of Customer Operations, is to stop using "answered on time" as our headline complaints measure and report the share of closed complaints that end in relief, and that we review explanation-only closures, because timeliness is near-perfect while about 79% of closed complaints end with an explanation only.
For privacy concerns of the complainants, the prototype will not require the login, so their names will not be reflected in the complaint. Also when a person make a complaint it will show less than 3 if its one or 2 but will show 3 if its 3, this will afford complainants a level of privacy and the claims will not point to them. 
The prototype also hides company names as it presents an aggregated complaint information rather than identifying individual companies. 

7–9 December — Understanding leadership and evidence

After Victor's review my verdict today is "can't tell " because the missing fields belong in what the data cannot tell me, My hunch was developed thinking of the possible use of AI in the complaints, developed from previous class work, in which we saw how AI was used in complaints and, on the board it looked like there was a success of people being helped within a short period of time, yet when we looked deeper in the data we established that the Ai was indeed closing the complaints on time but people were not granted the relief sought, where an escalation was needed, such did not happen and there was evidence of more tickets being opened despite more being closed. unfortunately the dataset did not support my hunch on the use of AI and reopening of tickets but rather the data showed that there we more more complaints closed with just explanation only, less monetary relief.

The Block order and my typical company

Also the case evidence showed that the closure without monetary relief was referred to as "win rate" which is something that raises concern, as it may seem like (inferred) the company did what was necessary not to pay out complainants and somehow I can claim that they were avoiding payouts rather than issuing the customer with appropriate relief. This win rate sounds like the organisation counts not paying out as success, and this will directly influence the employees' priorities, clearly in this case they will continue closing cases without escalating them or trying to avoid payments at any cost. 
Also it was established that the company was using bulk messages to clear the queue, as way to close old cases but not resolving the customer's issues, the messages were asking if the customer did not receive a relief yet they knew very well they did not grant any relief.

Although my hunch was not satisfied by this data set, the data revealed something that is far more pressing, on how organisations can report an excellent compliant- handling performance while customers continue to experience unresolved problems because the leadership measures closure and timelines instead of meaningful resolution. 

I have been struggling with understanding the relationship between my hypothetical company, the real CFPB dataset, the Cash App case, and the leadership decision i am expected to make. Firstly I know that i am acting or assuming the seat of Head of Consumer operations at a typical company, but i needed to understand what this meant in real practice. I think genuinely i was getting confused if my typical company is mimicking the Cash App. i needed to understand whether i am investigating the Cash App's problem directly or imagining a similar problem at my hypothetical company.
One of my struggles was to understand if this is what companies do in real life, do the actually analyze data from other companies to identify risks and improve their own product or operations.

I also needed to understand my responsibility as a leader, needed to establish how evidence from other companies could support a decision about my hypothetical company without pretending to have access to its internal data. i believe this resulted from the approach from CA1 and CA2 where we had the data packages and all we did was just to analyze it.

Taking into consideration the Victor's  feedback, as a way to avoid assuming that a complaint was closed without a customer's problem being resolved, I have changed the Headline to "How do closed complaints end?"
also revised the opening paragraph to reflect clearly that the project examines how complaints are recorded as ending, rather than claiming to know the customer's altimate outcome.

9 December — Python analysis

For the very first time I used Python, my ai suggested that I use it as another method to make an independent analyses to what is have produced. I had to use it because the CFPB Consumer Complaint Database CSV files contained 4 851 531 rows, so combining and checking all of the records manually in excel would be slow. I used analysis.py to read the seven monthly complaint exports, covering January to August. I then filtered the complaints and selected 3 categories excluding the complaints involving Experian. Equifax, and TransUnion, which removed 3 759 and left 147 377 complaints.
Python identified 138 911 closed complaints in the selected dataset and calculated the complaints outcomes and timeliness figures. We grouped the results by product, month, consumer tags and company. Also included safeguards to hide small group figures and avoid exposing company names in the company-level summary.

10 December - Python and the second Check 

I used python as another method to verify my findings, "repeatable analysis method", instead of manually counting the records, python was used to apply the same filters, calculate the results and produce the figures that i could check again. It produced analysis.py which can be ran with the same source files to reproduce the calculated results. This has really supported my leadership decision as it provided more evidentiary support to make a decision and did not only relied on what the AI reproduced, so it came in handy as a checker. 

12 December- From Decision A to B

Claude suggested we move from decision A to B and i asked why. the answer was that the timeliness is incomplete, so the Decision B was adding the missing measure at the cost of nothing being removed, so now the relief share would show how complaints end which cannot be told by timeliness.
This matched my app.html as it already said B, so choosing it meant only the landing page will need the update.

15 December — Questioning the dataset scope

I should also mention that 79.2% uses the 138 911 closed complaints, not all 147 377 complaints that remained after excluding the bureau. The reason is that i did not count the "in progress" as closed. So the 79.2% figure uses 138 911 as a denominator not 147 377. At first i didn't understand why we were excluding the bureau, i asked why claude was removing them, and an explanation was that the aren't payments firms as my firm is imagined as a payment app and bureaus got to be in my three-product slice because people complain to them about credit cards. This however informed my decision to exclude them. We also found that the explanation only share with and without them barely moves.

Before committing my hunch I had it written down with a few notes, that were prepared to inform me on how to go about this project. This are saved in a folder called human-traces. 
