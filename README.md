# Online Food Ordering: Exploratory Data Analysis and Data Cleaning

A mini project in **exploratory data analysis (EDA)** and **data cleaning** on a survey of 388 customers in Bangalore, India, recording who orders food online and who does not. It covers missing-value imputation, outlier detection with the IQR rule, and the trimming and capping techniques.

## Dataset

`online.CSV`: 388 customers, 16 raw columns (12 useful after cleaning).

| Column | Description |
|---|---|
| `order_status` | Ordered food online: Yes (301, 77.6%) or No (87) |
| `Age` | 18 to 33 years (19 missing) |
| `Gender`, `Marital Status` | Male/Female; Single, Married, Prefer not to say |
| `employment_status` | Student, Employee, Self Employeed, House wife |
| `Monthly Income` | Five bands, from No Income to More than 50000 |
| `Educational Qualifications` | School to Ph.D |
| `Family size` | 1 to 6 (19 missing) |
| `latitude`, `longitude`, `Pin code` | Customer location in Bangalore (77 pin codes) |
| `Reviews` | Positive (317) or Negative (71) feedback |

## What the notebook does

1. Loads the data and drops four stray columns.
2. Explains and applies **imputation**: the mean for `Family size` (rounded down to 3) and the median for `Age` (24).
3. Explains **outliers** and the two ways to fix them: *trimming* (remove them) and *capping* (clip them to the limits).
4. Computes the IQR limits for `Age` (Q1 = 23, Q3 = 26, IQR = 3, so limits 18.5 and 30.5) and applies capping.

## Findings

Order rate overall: **77.6%**. The groups below differ significantly (chi-square tests, p < 0.05) unless noted. These findings are extra analysis I computed from the data; the notebook cleans the data but does not analyse it.

| Group | Order rate |
|---|---|
| Students | **88.9%** (207 customers) |
| Self-employed / Employees | 63.0% / 64.4% |
| No income | **87.7%** (187) |
| 25001 to 50000 income | 60.9% (the lowest rate of any income band; 69 customers) |
| Single | **85.4%** (268) |
| Married | 61.1% (108) |
| Post Graduate | 84.5% (vs Graduate 71.8%) |
| Positive review | 89.3% (317) |
| Negative review | 25.4% (71) |
| Female / Male | 75.9% / 78.8% (**not significant**, p = 0.58) |

Ordering is concentrated among **young, single students with no income**. Customers who ordered are younger on average (24.3 against 26.0 years). Gender makes no real difference. Reviews are a result of ordering rather than a cause, so they should not be used to predict whether someone orders.

## Data quality issues found

- **Missing values:** 19 rows have both `Age` and `Family size` missing (the same rows). They are mostly students (12 of 19).
- **Stray columns:** `Unnamed: 0` (an index), `Unnamed: 13` (an exact copy of `order_status`), `9` (completely empty) and `#@%` (6 junk values such as "swiggyscount" and "*7435").
- **Text problems:** `Reviews` has the value `"Negative "` with a trailing space; "Self Employeed" is misspelled.
- **Duplicate rows:** 97 of 388 rows are exact duplicates of another row (94 after ignoring the index), probably repeated survey submissions or a copied dataset; the notebook does not check.

## Known issues in the original notebook

- **The missing-value check prints zero for every column** (`df.isnull().sum()`), yet `Age` and `Family size` clearly contain 19 missing values each, so that cell's output is stale or from a different run.
- **Capping turns valid ages into fractions.** The IQR rule flags ages 31 to 33 (23 customers) as outliers only because most customers are 23 to 26; those are real ages. Capping rewrites them as 30.5, and the single 18-year-old as 18.5. Ages like this should be kept.
- **Family size is filled with the mean**, although the notebook's own rule says to use the median when outliers exist; `int()` also rounds 3.30 down to 3.
- No analysis of the cleaned data, no check for duplicates, and the `Reviews` trailing space is not fixed.

`clean_data.py` applies a corrected cleaning: it drops the stray columns, strips the text, fills `Age` and `Family size` with the median and keeps real ages.

## Getting started

```bash
git clone https://github.com/<your-username>/online-food-ordering-eda.git
cd online-food-ordering-eda
pip install -r requirements.txt
jupyter notebook Mini_Project_EDA.ipynb
python clean_data.py     # optional: corrected cleaning, writes online_clean.csv
```

Change `/content/online.CSV` in the notebook to `online.CSV` if you are not on Colab.

## Project structure

```
.
├── Mini_Project_EDA.ipynb
├── online.CSV
├── clean_data.py
├── Project_Report.pdf
├── assets/
│   ├── order_rate_by_group.png
│   └── age_distribution.png
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

## Limitations

- 388 survey respondents in one city; the results do not describe other places.
- Some groups are small (12 customers with "Prefer not to say", 2 uneducated, 9 house wives).
- Possible duplicate rows may overstate some patterns.

## Tech stack

Python · pandas · NumPy · SciPy · seaborn · matplotlib · Jupyter / Google Colab

## License

MIT, see [LICENSE](LICENSE).
