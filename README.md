# 📊 Exploratory Data Analysis — Amazon Product Reviews

An exploratory data analysis (EDA) project built as part of the **CodeAlpha Data Analytics Internship**, digging into a dataset of Amazon product reviews to uncover patterns in ratings, review length, helpfulness, and time trends.

## 📋 Overview

Rather than just running `.describe()` and calling it done, this project starts by defining the actual questions worth answering, then works through the data to answer them:

1. What does the data look like — types, size, missing values, duplicates?
2. How are star ratings distributed — mostly positive, negative, or balanced?
3. Is there a relationship between review length and rating?
4. Do "more helpful" reviews skew toward a particular rating?
5. Is there a time-based pattern in review volume?
6. What data quality issues need fixing before further analysis?

## 🛠️ Built With

- [pandas](https://pandas.pydata.org/) — data loading, cleaning, and aggregation
- [numpy](https://numpy.org/) — numerical operations
- [SciPy](https://scipy.org/) — statistical tests (t-test, Pearson correlation)

## 📦 Installation

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
pip install pandas numpy scipy
```

## ▶️ Usage

Make sure the raw dataset is placed at `data/amazon_reviews_raw.csv`, then run:

```bash
python task2_eda.py
```

The script prints a structured analysis to the console covering data structure, quality checks, rating distribution, hypothesis tests, and anomalies, then saves a cleaned dataset to `data/amazon_reviews_clean.csv`.

## 🔍 Key Findings

- **Ratings are heavily skewed positive** — 58.2% of reviews are 5-star, while only 13.5% are 1- or 2-star, a common pattern in e-commerce review data.
- **Unhappy customers write more** — 1-star reviews average 202 words vs. 116 for 5-star reviews, a statistically significant difference (t = 2.63, p = 0.0099).
- **Helpfulness isn't tied to rating overall** (r = -0.019, p = 0.54), but 1-star reviews attract the *most* helpful votes on average — shoppers seem to specifically seek out critical reviews.
- **Review volume grew steadily** from 2009, peaking in 2013, before dropping off in 2014 (likely a partial year in the data).
- **~10% of reviews are unusually long** (>364 words by the IQR method), with the longest at 2,079 words — flagged for a manual spam/data-quality check.

Full write-up with methodology and tables is in [`Task2_EDA_Report.md`](Task2_EDA_Report.md).

## 📁 Project Structure

```
.
├── task2_eda.py                  # Main EDA script
├── Task2_EDA_Report.md           # Full written report of findings
├── data/
│   ├── amazon_reviews_raw.csv    # Raw input dataset
│   └── amazon_reviews_clean.csv  # Cleaned output dataset (997 rows)
└── README.md
```

## ➡️ What's Next

The cleaned dataset produced here feeds directly into:
- **Task 3 — Visualization**, using the parsed helpfulness columns, word counts, and dates
- **Task 4 — Sentiment Analysis**, comparing text sentiment against star ratings

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙋 Author

Created as part of the **CodeAlpha Data Analytics Internship** program.
