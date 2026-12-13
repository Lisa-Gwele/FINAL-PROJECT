Funny thing is just today I understand what the lecture always meant by "commit your hunch", just meant it save it to your GitHub repository and this will have a time stamp.
I had a great chat with Claude, and I shared the work we've done in CA1 and CA2 and now what is required by this project. And i was able to find data sets that was the best candidate for this project, suggestion was CFPB Consumer Complaints DataBase.
Before it could open it it told me to first commit my Hunch.

My struggle was how do i develop the hunch if i don,t know what the is about. so i opened the data set and saw it was customer complaints, if they were resolved timely or not, the financial product, and i remembered what we.ve worked from the begining of our classes, so that where and how i got my hunch.

The struggle was also the corrupted files i had to redownload the, but eventually they opened. When i was checking if i was getting the same count as my AI I struggled with wrong count as my selected product were not ones selected by AI. I questioned its count and i saw that our product selection was not similar. 
my hunch did not stand, it is mot supported as the data has no reopenings and no II field, so it was not tested directly. Now my decision sentence will have to definitely follow the data and not just the hunch.
Because we have established that 4 in 5 closed complaints end with an explanation and nothing else, and about 14% end with money back, additionally, the timeliness look almost perfect so the story is: the timeliness metric says "fine" and the outcome mix says most people get no remedy.

The decision is therefore, As Head of Customer Operations, I propose we stop using "answered on time" as our headline complaints measure and report the share of closed complaints that end in relief, and that we review explanation-only closures, because timeliness is near-perfect while about 79% of closed complaints end with an explanation only.

For privacy concerns of the complainants, the app will not require the login, so their names will not be reflected in the complaint.

7/12/2026 my verdict today is "can't tell " because the missing fields belong in what the data cannot tell me .

9/12/2026 I have been struggling with understanding the relationship between my hypothetical company, the real CFPB dataset, the Cash App case, and the leadership decision i am expected to make. Firstly I know that i am acting or assuming the seat of Head of Consumer operations at a typical company, but i needed to understand what this meant in real practice. I think genuinely i was getting confused if my typical company is mimicking the Cash App. i needed to understand whether i am investigating the Cash App's problem directly or imagining a similar problem at my hypothetical company.

One of my struggles was to understand if this is what companies do in real life, do the actually analyze data from other companies to identify risks and improve their own product or operations.

I also needed to understand my responsibility as a leader, needed to establish how evidence from other companies could support a decision about my hypothetical company without pretending to have access to its internal data. i believe this resulted from the approach from CA1 and CA2 where we had the data packages and all we did was just to analyze it.

Taking into consideration the feedback, as a way to avoid assuming that a complaint was closed without a customer's problem being resolved, I have changed the Headline to "How do closed complaints end?"
also revised the opening paragraph to reflect clearly that the project examines how complaints are recorded as ending, rather than claiming to know the customer's altimate outcome.

9/12/2026
For the very first time I used Python, my ai suggested that I use it as another method to make an independent analyses to what is have produced. I had to use it because the CFPB Consumer Complaint Database CSV files contained 4 851 531 rows, so combining and checking all of the records manually in excel would be slow. I used analysis.py to read the seven monthly complaint exports, covering January to August. I then filtered the complaints and selected 3 categories excluding the complaints involving Experian. Equifax, and TransUnion, which removed 3 759 and left 147 377 complaints.

Python identified 138 911 closed complaints in the selected dataset and calculated the complaints outcomes and timeliness figures. We grouped the results by product, month, consumer tags and company. Also included safeguards to hide small group figures and avoid exposing company names in the company-level summary.




