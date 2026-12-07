# Olist E-Commerce: Customer Retention & Segmentation Analysis

Analysis of 96,211 delivered orders from 93,104 customers on the Brazilian
marketplace Olist (Jan 2017 – Aug 2018), examining why the platform grew
revenue 8x while retaining almost no customers.

## Key findings

1. **Repeat purchase rate is 3.0%** (2,789 of 93,104 customers). Month-1
   cohort retention runs 0.2–0.7%, roughly two orders of magnitude below
   typical e-commerce benchmarks.
2. **Growth was acquisition-driven and had already stalled.** Orders peaked
   at ~7,000/month in early 2018 and declined through August, while revenue
   held flat near R$1M — average order value rose as volume fell.
3. **Black Friday customers churned fastest.** The Nov 2017 cohort was the
   largest (7,061 customers) but decayed faster than neighbouring cohorts
   (0.11% at month 6 vs 0.30% for Jun 2017), suggesting discount-led
   acquisition attracted less loyal customers.
4. **Revenue is concentrated.** 37.6% of customers generate 68.3% of revenue.
   k-means independently found a single cluster (29.4% of customers) driving
   57.3% of revenue.

## Recommendations

1. **Target lapsed high-value customers** (22.1% of base, 40.0% of revenue,
   avg. 335 days since purchase) with win-back campaigns — the largest
   revenue pool with a demonstrated willingness to spend.
2. **Convert recent high-value one-timers** (15.5% of customers, R$302 avg.)
   into repeat buyers; they most closely resemble the loyal segment.
3. **Re-evaluate discount-led acquisition.** Measure Black Friday cohorts on
   lifetime value, not acquisition volume.

## Method

- **Data:** 9 tables loaded into SQLite; joins validated for duplication.
- **SQL:** CTEs, aggregations and multi-table joins for cohort construction,
  revenue and category analysis.
- **Cohort analysis:** customers grouped by first-purchase month, tracked
  monthly thereafter.
- **Segmentation:** RFM scoring (quintiles) plus k-means (k=4, chosen by
  elbow method) on standardised, log-transformed features.

## Assumptions & limitations

- **Customer identity:** `customer_unique_id` used, not `customer_id` — the
  latter is generated per order (99,441 IDs vs 96,096 people). Using it would
  have reported ~0% retention.
- **Orders:** delivered only (96,478 of 99,441); in-progress orders excluded
  as outcomes are unknown.
- **Window:** Jan 2017 – Aug 2018. 2016 and Sep–Oct 2018 are partial months
  (Nov 2016 absent entirely) and would create artificial edge effects.
- **Frequency in RFM:** quintile scoring was not possible — over 75% of
  customers have frequency 1 — so a binary repeat flag was used instead.
- **Small denominators:** with retention under 1%, month-1 retained customers
  number in the tens. Cohort-to-cohort differences are noisy; the Black Friday
  pattern is reported because it persists across several consecutive periods.
- **Category analysis** covers only products with a translated category name;
  inner joins drop the remainder.
- **Snapshot date** for recency fixed at 2018-09-01.
- Revenue uses `payment_value` (includes freight); category revenue uses
  item `price` (excludes it).

## Repo structure

data/        raw Olist CSVs, gzipped (see data/README.md for source and license)
notebooks/   analysis notebook
outputs/     charts and segment tables

## Reproducing

pip install -r requirements.txt
python load_data.py      # builds olist.db from the CSVs in data/
jupyter notebook notebooks/01_exploration.ipynb

## Data source

[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce),
licensed [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
