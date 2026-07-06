"""
BLR Municipality Issue Log — Analysis
Data source: I Change My City (opencity.in) — BBMP civic issue log
https://data.opencity.in/dataset/i-change-my-city-data/resource/a60abf5c-3a15-4967-af32-c3074248580f

"""

import pandas as pd

# 1. LOAD
# The raw CSV has a non-UTF-8 character (a curly quote) inside one
# complaint description, so the default encoding fails. latin1 reads
# every byte without erroring.
df = pd.read_csv("data/civic_issues.csv", low_memory=False, encoding="latin1")

print(f"Loaded {len(df):,} rows, {len(df.columns)} columns\n")

# 2. CLEAN
# The created_at column mixes two date formats in the same column:
#   '1-1-2019 06:33'   (dash separated)
#   '1/13/2019 7:34'   (slash separated)
# format="mixed" lets pandas detect the format per-row instead of
# assuming one format for the whole column. Without this, ~9,600
# rows (60%) silently fail to parse and get dropped from any
# time-based analysis.
df["created_at"] = pd.to_datetime(
    df["created_at"], format="mixed", dayfirst=False, errors="coerce"
)

unparsed = df["created_at"].isna().sum()
print(f"Unparsed dates after cleaning: {unparsed}")

df["year"] = df["created_at"].dt.year

# civic_agency_title has ~655 blank/NULL values — leave them out of
# agency-level breakdowns rather than guessing at a value.
print(f"Rows missing civic agency: {df['civic_agency_title'].isna().sum()}\n")

# 3. HEADLINE STATS
total = len(df)
resolved_pct = (df["complaint_status_title"] == "Resolved").mean() * 100
bbmp_pct = (df["civic_agency_title"] == "BBMP").mean() * 100

top3_categories = df["category_title"].value_counts().head(3)
top3_share = top3_categories.sum() / total * 100

print("=== HEADLINE STATS ===")
print(f"Total complaints: {total:,}")
print(f"% marked Resolved: {resolved_pct:.1f}%")
print(f"% routed to BBMP: {bbmp_pct:.1f}%")
print(f"Top 3 categories share of total: {top3_share:.1f}%")
print(top3_categories, "\n")

# 4. RESOLUTION RATE BY CATEGORY
print("=== RESOLUTION RATE BY CATEGORY (top 6 by volume) ===")
top_cats = df["category_title"].value_counts().head(6).index
for cat in top_cats:
    sub = df[df["category_title"] == cat]
    rate = (sub["complaint_status_title"] == "Resolved").mean() * 100
    print(f"{cat:55s} n={len(sub):5d}  resolved={rate:5.1f}%")
print()

# 5. YEARLY TREND
print("=== COMPLAINTS FILED BY YEAR ===")
print(df["year"].value_counts().sort_index(), "\n")


# 6. OPEN BACKLOG BY WARD
print("=== TOP 5 WARDS BY OPEN COMPLAINTS ===")
open_df = df[df["complaint_status_title"] == "Open"]
print(open_df["ward_title"].value_counts().head(5), "\n")

# 7. ENGAGEMENT: COMMENT COUNT BY STATUS
print("=== AVG COMMENT COUNT BY STATUS ===")
print(df.groupby("complaint_status_title")["comment_count"].mean().round(2))
