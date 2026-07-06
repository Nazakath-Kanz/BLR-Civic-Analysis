# BLR Municipality Issue Log — Analysis

Analysis of 16,071 civic complaints from Bengaluru's "I Change My City" BBMP issue log
([data source](https://data.opencity.in/dataset/i-change-my-city-data/resource/a60abf5c-3a15-4967-af32-c3074248580f)),
covering Jan 2019 – Jul 2022.

## Setup

```bash
git clone <your-repo-url>
cd blr-civic-analysis
pip install -r requirements.txt
```

Place the downloaded CSV at `data/civic_issues.csv`.

## Run

```bash
python analyze.py
```

## What the cleaning step does

The raw file has two data-quality issues that needed handling before any analysis
would be accurate:

1. **Encoding** — one complaint description contains a non-UTF-8 character, so the
   file is read with `encoding="latin1"` instead of the default.
2. **Mixed date formats** — the `created_at` column mixes `D-M-YYYY` and `M/D/YYYY`
   style timestamps in the same column. Using `pd.to_datetime(..., format="mixed")`
   lets pandas detect the format per row; without it, ~60% of rows fail to parse
   and get silently dropped from any time-based analysis.

## Key findings

- Only 30.7% of all complaints are ever marked Resolved
- 79.8% of complaints route to a single agency (BBMP)
- Two categories — Roads/Footpaths and Garbage — account for 62% of total volume
- Resolution rate varies sharply by category: Garbage (49.8%) vs. Yellow Spot / public
  urination hotspots (2.3%), despite the latter having nearly 1,000 logged complaints
- Complaint filing volume dropped sharply from 2019 to 2022, notably through the 2020
  lockdown period, and never recovered to pre-2020 levels
- Open complaint backlog is concentrated in outer wards (Bellanduru, Horamavu, Begur)
- Re-opened complaints average 4.9 comments vs. 0.2 for complaints still open — the
  system tends to respond once a citizen escalates, rather than proactively
