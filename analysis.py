import sqlite3, re, pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Font

# 1. Load and clean
df = pd.read_csv('data/telco.csv')
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
blank = int(df['TotalCharges'].isna().sum())
df['TotalCharges'] = df['TotalCharges'].fillna(0)  # blanks are new customers (tenure 0)
df = df.drop_duplicates('customerID')
print(f'{len(df)} customers, {blank} blank TotalCharges fixed, churn {df.Churn.eq("Yes").mean():.1%}')

# 2. Query with SQL
con = sqlite3.connect(':memory:')
df.to_sql('customers', con, index=False)
parts = re.split(r'-- name: (.+)\n', open('queries.sql').read())[1:]

# 3. Excel dashboard
wb = Workbook(); wb.remove(wb.active)
for name, sql in zip(parts[::2], parts[1::2]):
    res = pd.read_sql(sql, con); print(f'\n{name}\n', res.assign(rate=(res.churned/res.customers).round(3)))
    ws = wb.create_sheet(name)
    ws.append(['Segment', 'Customers', 'Churned', 'Churn rate'])
    for i, r in enumerate(res.itertuples(index=False), 2):
        ws.append([r.segment, int(r.customers), int(r.churned), f'=C{i}/B{i}'])
        ws[f'D{i}'].number_format = '0.0%'
    for row in ws:
        for c in row: c.font = Font(name='Arial', bold=c.row == 1)
    for col in 'ABCD': ws.column_dimensions[col].width = 18
    ch = BarChart(); ch.title = f'Churn rate {name.lower()}'; ch.legend = None; ch.roundedCorners = False
    ch.add_data(Reference(ws, min_col=4, min_row=1, max_row=ws.max_row), titles_from_data=True)
    ch.set_categories(Reference(ws, min_col=1, min_row=2, max_row=ws.max_row))
    ch.title.overlay = False; ch.x_axis.delete = False; ch.y_axis.delete = False
    ws.add_chart(ch, 'F2')
wb.save('churn_dashboard.xlsx')
