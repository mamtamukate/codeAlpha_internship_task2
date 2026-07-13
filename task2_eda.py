"""
CodeAlpha Data Analytics Internship
Task 2: Exploratory Data Analysis (EDA)

Dataset: Amazon product reviews (reviewer, rating, review text, helpfulness votes,
review date, etc.)

Before touching the data, I wrote down the questions I actually wanted this
EDA to answer -- that's the point of Task 2, not just running .describe() and
calling it a day.

MEANINGFUL QUESTIONS I'M ASKING:
1. What does the data actually look like -- types, size, missing values, duplicates?
2. How are star ratings distributed? Are reviews mostly positive, mostly negative,
   or balanced?
3. Is there a relationship between review length and the rating given? (Do angry
   or delighted customers write more?)
4. Do "more helpful" reviews tend to have different ratings than less helpful ones?
5. Is there any time-based pattern in review volume?
6. What data quality issues exist that would need cleaning before further analysis
   (missing text, duplicate reviews, corrupted rows, outliers)?
"""

import pandas as pd
import numpy as np
from scipy import stats

pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)

# ---------------------------------------------------------------------------
# 1. LOAD & INSPECT STRUCTURE
# ---------------------------------------------------------------------------
df = pd.read_csv("data/amazon_reviews_raw.csv")
df = df.drop(columns=[c for c in df.columns if c.startswith("Unnamed")])

print("=" * 70)
print("1. DATA STRUCTURE")
print("=" * 70)
print(f"Shape: {df.shape[0]} rows, {df.shape[1]} columns\n")
print("Column types:")
print(df.dtypes, "\n")
print("First few rows:")
print(df.head(3), "\n")

# ---------------------------------------------------------------------------
# 2. DATA QUALITY CHECK (missing values, duplicates, weird rows)
# ---------------------------------------------------------------------------
print("=" * 70)
print("2. DATA QUALITY ISSUES")
print("=" * 70)

missing = df.isna().sum()
missing = missing[missing > 0]
print("Missing values per column:")
print(missing if len(missing) else "None found", "\n")

dupes = df.duplicated(subset=["reviewerID", "asin", "reviewText"]).sum()
print(f"Exact duplicate reviews (same reviewer+product+text): {dupes}")

# 'helpful' column is stored as a stringified list like "[2, 3]" -> parse it
df["helpful"] = df["helpful"].fillna("[0, 0]")
helpful_parsed = df["helpful"].str.strip("[]").str.split(",", expand=True)
df["helpful_votes_up"] = pd.to_numeric(helpful_parsed[0], errors="coerce").fillna(0).astype(int)
df["helpful_votes_total"] = pd.to_numeric(helpful_parsed[1], errors="coerce").fillna(0).astype(int)

bad_helpful = (df["helpful_votes_up"] > df["helpful_votes_total"]).sum()
print(f"Rows where 'helpful' up-votes exceed total votes (impossible): {bad_helpful}")

# drop rows with no review text -- can't analyze what isn't there
before = len(df)
df = df.dropna(subset=["reviewText"]).copy()
print(f"Dropped {before - len(df)} rows with missing review text -> {len(df)} rows remain\n")

# ---------------------------------------------------------------------------
# 3. RATING DISTRIBUTION
# ---------------------------------------------------------------------------
print("=" * 70)
print("3. RATING DISTRIBUTION")
print("=" * 70)
rating_counts = df["overall"].value_counts().sort_index()
rating_pct = (rating_counts / len(df) * 100).round(1)
print(pd.DataFrame({"count": rating_counts, "pct": rating_pct}), "\n")

pct_5_star = rating_pct.get(5.0, 0)
pct_1_2_star = rating_pct.get(1.0, 0) + rating_pct.get(2.0, 0)
print(f"-> {pct_5_star}% of reviews are 5-star; only {pct_1_2_star}% are 1-2 star.")
print("   This dataset is heavily skewed toward positive reviews -- a common")
print("   pattern in e-commerce review data (happy/neutral customers rate less")
print("   often, and platforms surface products people already liked).\n")

# ---------------------------------------------------------------------------
# 4. REVIEW LENGTH vs RATING (hypothesis test)
# ---------------------------------------------------------------------------
print("=" * 70)
print("4. HYPOTHESIS: Does review length differ by rating?")
print("=" * 70)
df["review_word_count"] = df["reviewText"].str.split().str.len()

length_by_rating = df.groupby("overall")["review_word_count"].agg(["mean", "median", "count"]).round(1)
print(length_by_rating, "\n")

low = df.loc[df["overall"] == 1.0, "review_word_count"].dropna()
high = df.loc[df["overall"] == 5.0, "review_word_count"].dropna()
if len(low) > 1 and len(high) > 1:
    t_stat, p_val = stats.ttest_ind(low, high, equal_var=False)
    print(f"T-test (1-star vs 5-star word count): t={t_stat:.2f}, p={p_val:.4f}")
    if p_val < 0.05:
        direction = "longer" if low.mean() > high.mean() else "shorter"
        print(f"-> Statistically significant (p<0.05): 1-star reviews are {direction}")
        print(f"   on average than 5-star reviews ({low.mean():.1f} vs {high.mean():.1f} words).")
    else:
        print("-> No statistically significant difference at p<0.05.")
print()

# ---------------------------------------------------------------------------
# 5. HELPFULNESS vs RATING
# ---------------------------------------------------------------------------
print("=" * 70)
print("5. Do more 'helpful' reviews skew toward a particular rating?")
print("=" * 70)
helpful_by_rating = df.groupby("overall")["helpful_votes_total"].mean().round(2)
print(helpful_by_rating, "\n")

corr, corr_p = stats.pearsonr(df["overall"], df["helpful_votes_total"])
print(f"Correlation (rating vs total helpful votes): r={corr:.3f}, p={corr_p:.4f}\n")

# ---------------------------------------------------------------------------
# 6. TIME-BASED PATTERN
# ---------------------------------------------------------------------------
print("=" * 70)
print("6. Review volume over time")
print("=" * 70)
df["review_date"] = pd.to_datetime(df["reviewTime"], format="%m %d, %Y", errors="coerce")
df["review_year"] = df["review_date"].dt.year
reviews_per_year = df["review_year"].value_counts().sort_index()
print(reviews_per_year, "\n")

# ---------------------------------------------------------------------------
# 7. ANOMALIES / OUTLIERS
# ---------------------------------------------------------------------------
print("=" * 70)
print("7. Anomalies")
print("=" * 70)
q1, q3 = df["review_word_count"].quantile([0.25, 0.75])
iqr = q3 - q1
upper_fence = q3 + 1.5 * iqr
outliers = df[df["review_word_count"] > upper_fence]
print(f"Reviews flagged as unusually long (word count > {upper_fence:.0f}): {len(outliers)}")
print(f"Longest review: {df['review_word_count'].max()} words\n")

df.to_csv("data/amazon_reviews_clean.csv", index=False)
print("Saved cleaned dataset -> data/amazon_reviews_clean.csv")
