# Customer Behaviour & Segmentation Analysis

An end-to-end customer analytics portfolio project using Python and Tableau to identify valuable customer groups, assess repeat purchasing, and inform customer retention strategies. 

## Interactive dashboard

[View the dashboard on Tableau Public](https://public.tableau.com/views/CustomerBehaviourSegmentationAnalysis/CustomerOverview)

### Customer Overview

![Customer Overview dashboard](customer-overview.png)

### Customer Insights

![Customer Insights dashboard](customer-insights.png)

## Business questions

- Which customer segments generate the most purchase revenue?
- How many customers make repeat purchases?
- Which groups could be prioritized for loyalty or re-engagement campaigns?
- How do recency, purchase frequency and spending differ across customer segments?
- How is purchase revenue distributed geographically?

## Dataset

The [UCI Online Retail dataset](https://archive.ics.uci.edu/dataset/352/online-retail) contains historical transactions from a UK-based online retailer between 1 December 2010 and 9 December 2011. Prices are in British pounds (GBP).

| Metric | Result |
|---|---:|
| Original transaction line items | 541,909 |
| Cleaned purchase line items | 392,692 |
| Identified customers | 4,338 |
| Purchase revenue | £8,887,208.89 |
| Average spending per customer | £2,048.69 |
| Repeat customers | 2,845 (65.58%) |
| One-time customers | 1,493 (34.42%) |

Purchase revenue refers to positive purchases by identified customers after cleaning, not net revenue or profit.

## Tools and methodology

- **Python, pandas and NumPy:** exploratory data analysis, cleaning, feature engineering, RFM scoring and customer segmentation.
- **openpyxl:** loading the original Excel dataset.
- **Tableau Public:** interactive KPI cards, segment comparisons, repeat-purchase analysis, RFM visualization and geographic revenue analysis.

### Data preparation

1. Inspected the data types, missing values and duplicate records.
2. Removed 5,268 exact duplicate rows.
3. Excluded records without customer identifiers and cancelled invoices.
4. Retained only positive quantities and unit prices.
5. Calculated line-item purchase revenue as quantity multiplied by unit price.
6. Aggregated the cleaned purchase records into one row per customer.

The final dataset contains 392,692 purchase line items with no remaining missing values.

### RFM analysis

RFM summarizes three dimensions of customer purchasing behaviour:

| Dimension | Definition |
|---|---|
| Recency (R) | Days since the last recorded purchase, using 10 December 2011 as the reference date |
| Frequency (F) | Number of distinct purchase invoices |
| Monetary (M) | Total purchase revenue attributed to the customer |

Each dimension is scored on a relative 1–5 scale using percentile ranks. Lower recency and higher frequency or monetary values receive higher scores. Tied values receive average ranks, so the score groups are not necessarily equal in size.

Seven customer segments are assigned using the following rules in priority order (the first matching rule applies):

| Segment | Rule |
|---|---|
| Champions | R ≥ 4, F ≥ 4, M ≥ 4 |
| At-Risk Customers | R ≤ 2 and either F ≥ 3 or M ≥ 4 |
| Loyal Customers | R ≥ 3 and F ≥ 4 |
| High-Value Customers | M ≥ 4 |
| Recent Occasional Customers | R ≥ 4 and F ≤ 2 |
| Low-Activity Customers | R ≤ 2 |
| Developing Customers | All remaining customers |

A repeat customer is defined as someone with more than one distinct purchase invoice during the observed period.

## Key findings

| Segment | Customers | Purchase revenue | Average spending per customer |
|---|---:|---:|---:|
| Champions | 911 | £5,676,143.38 | £6,230.67 |
| At-Risk Customers | 817 | £1,084,243.65 | £1,327.10 |
| Loyal Customers | 381 | £823,495.76 | £2,161.41 |
| High-Value Customers | 261 | £617,499.35 | £2,365.90 |
| Developing Customers | 830 | £368,753.52 | £444.28 |
| Low-Activity Customers | 910 | £254,769.08 | £279.97 |
| Recent Occasional Customers | 228 | £62,304.15 | £273.26 |

- **Revenue concentration:** Champions account for approximately 21% of customers and 63.87% of observed purchase revenue.
- **Retention opportunity:** At-Risk Customers contributed over £1.08 million in the observed period; their average recency was approximately 157 days.
- **Repeat purchasing:** 65.58% of identified customers placed more than one purchase invoice.
- **Customer value:** Average spending among Champions (£6,230.67) was much higher than the overall customer average (£2,048.69).

## Business recommendations

- Prioritize loyalty initiatives and personalized offers for Champions and Loyal Customers.
- Test targeted re-engagement campaigns for At-Risk Customers, starting with those who historically spent more.
- Encourage second purchases among Recent Occasional and Developing Customers through relevant product recommendations or follow-up campaigns.
- Evaluate campaign performance using controlled experiments, repeat purchase rates and incremental revenue rather than assuming that segmentation alone improves retention.

## Reproduce the analysis

1. Install Python 3.11 or a compatible newer version.
2. Download and extract the original dataset from the UCI link above.
3. Place `Online Retail.xlsx` in the same folder as `customer_analysis.py`.
4. Open a terminal in the project folder and run:

```bash
python -m pip install -r requirements.txt
python customer_analysis.py
```

The script produces `cleaned_online_retail.csv`, `customer_rfm.csv` and `customer_segment_summary.csv`. Use the customer-level RFM file for segmentation charts and the cleaned transaction-level file for country-level revenue analysis.

To explore the finished dashboard, use the Tableau Public link above. If the packaged workbook is included in the repository, it can also be opened in Tableau.

## Limitations

- The dataset is historical and does not represent current market conditions.
- Customers without identifiers and cancelled or non-positive transactions are excluded. Accordingly, the reported amounts are purchase revenue for identified customers, not net sales.
- Exact duplicate removal assumes identical rows are redundant; the raw data does not contain a unique line-item identifier.
- RFM segments are rule-based descriptions of observed behaviour, not a validated predictive churn model.
- Repeat purchase status is limited to the observed time window.
- The data does not include profit margins or campaign outcomes. Proposed marketing strategies are hypotheses to test, not demonstrated causal effects.

## Data attribution

Chen, D. (2015). *Online Retail* [Dataset]. UCI Machine Learning Repository.
[DOI: 10.24432/C5BW33](https://doi.org/10.24432/C5BW33).

Original dataset licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Derived data in this project has been cleaned, aggregated and segmented as described above.

## Author

**Lemmydoris Kondela** — [GitHub](https://github.com/Lemmydoris)
