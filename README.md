# Customer Churn Analysis
Which telecom customers are most likely to leave?

**Data:** IBM Telco Customer Churn sample dataset (github.com/IBM/telco-customer-churn-on-icp4d)
**Tools:** Python (pandas), SQL (SQLite), Excel (openpyxl)

## Run
    pip install pandas openpyxl
    python analysis.py

## Steps
1. Clean the data (blank TotalCharges, duplicate IDs).
2. Calculate churn by contract, internet service and tenure in SQL.
3. Export an Excel dashboard with charts.
