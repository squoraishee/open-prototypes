# Chatbot Co-authors

A working data analysis of Zenodo uploads that mention both consciousness and quantum physics. They went from 72 in 2024 to 4,780 in 2026 (through December 7). In a random sample of 68 readable 2026 papers, 14 say a chatbot helped and 7 list one as a co-author. Since Zenodo's April 27, 2026 AI policy, 38 uploads on the topic name a chatbot as a creator or contributor.

**Live page:** https://squoraishee.github.io/open-prototypes/chatbot-coauthors/

The page is unlisted (not linked from the site index, and marked noindex).

## Data

- `data/monthly.csv`: records per month of upload, 2018 to December 7, 2026.
- `data/half-years.csv`: half-year totals, control searches ("soil", "protein"), new first authors, and the share of records with a single author, an AI model in the creators list, and selected terms.
- `data/sample-2026-coded.csv`: the 70 sampled 2026 records and how each was coded.
- `data/after-policy-ai-listed.csv`: records uploaded after April 27, 2026 that name a chatbot as a creator or contributor.
- `code/`: the download, sampling and analysis scripts.

These numbers count what authors disclosed, not how much they used chatbots. The coding was done in one pass and has not been checked by a second reader.
