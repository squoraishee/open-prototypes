# Who Did the Math?

A data story about AI in theoretical physics. This fall, about 4 in 10 randomly sampled hep-th papers on arXiv said an AI model helped, up from about 1 in 20 a year earlier and none in fall 2024. Most of them say the AI worked on calculations, code or proofs. hep-th output is up 29% this year, and solo-authored papers are up 51%.

**Live page:** https://squoraishee.github.io/open-prototypes/who-did-the-math/

![Top of the page](screenshot.png)

## Data

- `data/monthly-by-category.csv`: monthly paper counts for hep-th, gr-qc, hep-ph and quant-ph since 2021, from arXiv's OAI-PMH metadata (pulled November 27, 2026). Each paper is counted once, under its main category.
- `data/disclosures.csv`: every sampled paper that says an AI model helped, with what it says the AI did. "math" means calculations, derivations, proofs or research code. "writing" means editing, figures or references only.
- `data/sample-*.json`: the arXiv IDs of every sampled paper. Each fall has 60 solo and 60 multi-author papers. Papers without an HTML version were dropped.

These numbers count what authors disclosed, not how much they used AI.
