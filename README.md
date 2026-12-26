# Zippto Night Owl: Are Late-Night Orders Making or Losing Money?

**India AI Open – Round 2 | Data Analyst (Build)**

## Project Overview

Zippto Night Owl is a data analytics project investigating whether late-night food delivery orders are profitable. The project analyzes order economics, customer behaviour, refund patterns, city-level performance, rider costs, and delivery efficiency.

The objective is to identify the factors affecting late-night profitability and recommend practical business improvements.

## Business Problem

Late-night orders may generate additional revenue but also involve higher operating costs, including rider expenses and night-store costs.

This analysis compares night and day performance to determine whether late-night operations create or destroy contribution margin.

## Dataset

The project uses the Zippto Night Owl v1.1 dataset.

| File | Description |
|---|---|
| orders.csv | Order transactions and delivery information |
| customers.csv | Customer information |
| stores.csv | Store information |
| riders.csv | Rider information |
| experiment_assignment.csv | Free-delivery experiment groups |
| cost_sheet.json | Business cost assumptions |
| cost_rider_by_hour.csv | Hourly rider costs |
| questions.md | 12 business questions |

## Tools and Technologies

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Data Cleaning and Exploratory Data Analysis
- Statistical and Business Analysis

## Project Structure

```text
Zippto_Night_Owl/
│
├── data/
│   ├── orders.csv
│   ├── customers.csv
│   ├── stores.csv
│   ├── riders.csv
│   ├── experiment_assignment.csv
│   ├── cost_sheet.json
│   └── cost_rider_by_hour.csv
│
├── notebooks/
│   └── 01_Data_Exploration.ipynb
│
├── reports/
│   ├── 01_order_distribution.png
│   ├── 02_contribution_margin.png
│   ├── 03_city_contribution.png
│   ├── 04_refund_rate.png
│   ├── 05_night_repeat_rate.png
│   ├── 06_experiment_lift.png
│   ├── 07_on_time_delivery.png
│   ├── questions.md
│   └── Zippto_Night_Owl_Final_Project_Report.pdf
│
└── README.md
```

## Data Preparation

The analysis included:

- Duplicate order removal.
- Test-order identification and exclusion.
- Standardization of inconsistent city names.
- Conversion of timestamps into Indian Standard Time (IST).
- Identification of night and day orders.
- Linking refund records to original orders.
- Validation of customer, store, rider, and experiment data.

**Cleaning result:** 3,702 duplicate rows were removed, leaving 336,547 cleaned order rows.

## Key Business Findings

| Metric | Night | Day |
|---|---:|---:|
| Contribution margin per order | -₹21.61 | ₹96.85 |
| Average order value | ₹473.80 | ₹573.82 |
| On-time delivery rate | 80.31% | 66.58% |
| Refund rate | 2.72% | 1.81% |

Additional findings:

- Night orders represent 16.89% of orders since launch.
- Hyderabad has the lowest night contribution margin per order at -₹52.15.
- Night repeat-customer rate is 85.72%.
- The free-delivery experiment group showed an observed 14.85% lift in average night orders per customer compared with control. Further statistical testing is required before making a causal claim.

## Business Recommendations

1. Review night-store operating costs and staffing arrangements.
2. Optimize rider allocation and hourly delivery costs.
3. Investigate Hyderabad's negative night contribution margin.
4. Reduce night refund rates through better order accuracy and delivery monitoring.
5. Retain repeat night customers through targeted offers.
6. Evaluate free-delivery promotions using contribution margin and statistical significance, not order growth alone.

## Visualizations

The `reports/` folder contains seven charts covering:

- Order distribution
- Contribution margin
- City-level contribution
- Refund rates
- Night repeat customers
- Experiment lift
- On-time delivery performance

## How to Run the Project

1. Clone or download this repository.
2. Install Python and Jupyter Notebook.
3. Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn jupyter
```

4. Open the project directory.
5. Launch Jupyter Notebook:

```bash
jupyter notebook
```

6. Open `notebooks/01_Data_Exploration.ipynb`.
7. Run the notebook cells in sequence.

## Final Report

The complete project report is available here:

[`Zippto_Night_Owl_Final_Project_Report.pdf`](reports/Zippto_Night_Owl_Final_Project_Report.pdf)

## Author

**Jashwanth Reddy Vanguri**

GitHub: [237y1a67e3-cyber](https://github.com/237y1a67e3-cyber)

---

*This project was developed as part of the India AI Open Round 2 Data Analyst (Build) challenge.*
