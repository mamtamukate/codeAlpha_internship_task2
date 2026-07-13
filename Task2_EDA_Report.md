# Task 2 — Exploratory Data Analysis (EDA)
**CodeAlpha Data Analytics Internship**

**Dataset:** Amazon product reviews — 999 reviews across 40 unique products, including star rating, review text, helpfulness votes, reviewer info, and review date.

---

## 1. Questions I asked before diving in

1. What does the data actually look like — types, size, missing values, duplicates?
2. How are star ratings distributed? Mostly positive, mostly negative, or balanced?
3. Do angrier (low-rating) reviewers write more or less than happy ones?
4. Do "more helpful" reviews skew toward a particular rating?
5. Is there a time trend in review volume?
6. What data quality issues need fixing before further analysis?

## 2. Data structure

- 999 rows × 9 original columns: `asin` (product ID), `helpful` (votes, stored as a string list), `overall` (1–5 star rating), `reviewText`, `reviewTime`, `reviewerID`, `reviewerName`, `summary`, `unixReviewTime`.
- Covers 40 distinct products, with review counts per product ranging from a handful up to 218 (one clearly dominant, heavily-reviewed product).

## 3. Data quality issues found

| Issue | Detail | Action taken |
|---|---|---|
| Missing review text | 2 rows | Dropped (can't analyze text that isn't there) |
| Missing reviewer name | 5 rows | Left as-is (not needed for analysis) |
| `helpful` column format | Stored as a string like `"[12, 15]"` instead of two numeric columns | Parsed into `helpful_votes_up` / `helpful_votes_total` |
| Exact duplicate reviews | 0 found | None needed |
| Logically impossible helpful votes (up-votes > total votes) | 0 found | None needed |

Cleaned dataset saved to `amazon_reviews_clean.csv` (997 rows) for use in Tasks 3 and 4.

## 4. Key findings

**Rating distribution is heavily skewed positive:**
- 58.2% of reviews are 5-star; only 13.5% are 1- or 2-star.
- This is a very typical pattern for e-commerce reviews — people who feel neutral rarely bother to review, and the platform tends to surface products people already liked.

**Hypothesis test — does review length depend on rating?**
- 1-star reviews average 202 words; 5-star reviews average only 116 words.
- An independent t-test comparing 1-star vs 5-star word counts gave **t = 2.63, p = 0.0099** — statistically significant at the 0.05 level.
- **Takeaway:** dissatisfied customers write substantially longer reviews than satisfied ones, likely because they're explaining *what went wrong* in detail, while happy customers tend to leave short praise.

**Helpfulness vs. rating:**
- Correlation between star rating and total helpful votes: **r = -0.019, p = 0.54** — essentially no linear relationship.
- Interestingly, 1-star reviews average the *highest* number of helpful votes (9.53) despite being the minority — suggesting other shoppers specifically seek out critical reviews before purchasing, even though most reviews are positive.

**Time trend:**
- Review volume grows steadily from 2009 through a peak in 2013 (325 reviews), consistent with the product/platform maturing, then drops in 2014 (likely a partial year in the data).

**Anomalies:**
- 97 reviews (~10%) are flagged as unusually long via the IQR method (>364 words).
- The single longest review is 2,079 words — worth a manual check to confirm it isn't spam or a corrupted scrape rather than a genuinely detailed review.

## 5. What this sets up for later tasks

- The cleaned dataset (with parsed helpfulness columns, word counts, and dates) feeds directly into **Task 3 (Visualization)**.
- The rating + review text columns feed into **Task 4 (Sentiment Analysis)**, where I can check whether sentiment scores actually agree with the star ratings.
