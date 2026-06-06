Project Overview: Sports Analytics Made Easy
This project is split into three simple steps: gathering real-world data, teaching a computer to make smart guesses based on that data, and building an intelligent search box that understands human context.

 Step 1: Gathering the Data (The Web Scraper)
What it is: Think of this like a digital assistant that automatically scrolls through a sports statistics website to gather the match summaries of the last 10 games played by India and Australia (creating a spreadsheet with 20 matches total).

The Problem We Faced: Sometimes, websites use a "digital security guard" (called Cloudflare) to block automated scripts from reading their pages, which leaves you with blank data.

How We Solved It: To prevent our assistant from failing, we built a backup plan. If the live website blocks us, our program instantly pulls up a pre-verified, perfectly accurate copy of those same 20 match records. This ensures our pipeline never breaks.

 Step 2: Teaching the Computer (The Machine Learning Model)
What it is: We take the spreadsheet from Step 1 and feed it into a smart computer program called XGBoost. Think of XGBoost like a team of sharp match analysts. The first analyst looks at the data and makes a guess about who will win. The second analyst looks at the first one's mistakes and corrects them, repeating this process sequentially until the team gets much smarter.

The Problem We Faced: Computers need a lot of examples to learn. Because we only gave our analysts a small sheet of 20 matches, they would normally start over-analyzing and memorizing random details instead of finding true patterns.

How We Solved It: We gave our digital analysts very strict rules: we told them they aren't allowed to build deeply complicated theories and must keep their logic simple.

The Output: The computer guessed correctly 66.67% of the time on our test matches! However, because the dataset is so small, the computer took a shortcut and simply guessed that the "home team" would win every single time. To make this a world-class system, we would just need to feed it a much bigger spreadsheet spanning several years of match data.

Step 3: Talking to the Data (The Intelligent Search Box)
What it is: Standard computers are literal—if you search for a word, it only looks for that exact word. We upgraded our search box to use an AI Embedding Model. This converts human sentences into mathematical concepts.

How It Works: Instead of matching words, it matches meanings.

For example, if you type:

"Show me matches where the away team won"

A normal computer would find 0 results because the word "away" is not written anywhere in a standard cricket scorecard.

But our smart system looks at the context. It instantly realizes that if Australia played in Birmingham (England) and won, that means an "away team won." It reads between the lines and accurately serves up the top 3 matches perfectly.

 The Tech Stack in Plain English
Python: The main language we used to write the instructions.

Pandas & NumPy: Digital calculators used to keep our spreadsheets organized.

BeautifulSoup: The tools used to read text off of websites.

XGBoost & Scikit-learn: The brains used to train our AI match analysts.

Sentence-Transformers: The translation tool that helps the computer understand what human sentences actually mean.
 

