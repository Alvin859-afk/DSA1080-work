"""Run the complete data cleaning, analysis and Matplotlib chart pipeline."""
from pathlib import Path
import sys
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from src.analysis_utils import build_item_level_dataset, clean_item_level_dataset, profile_dataset, category_sales, monthly_sales, delivery_by_region

RAW = ROOT/'data'/'raw'; PROCESSED = ROOT/'data'/'processed'; VISUALS = ROOT/'visuals'; REPORT = ROOT/'report'
for p in [PROCESSED,VISUALS,REPORT]: p.mkdir(parents=True,exist_ok=True)

raw = build_item_level_dataset(RAW)
raw.to_csv(PROCESSED/'01_initial_item_level.csv',index=False)
print('INITIAL DATASET:', profile_dataset(raw))
clean, cleaning_log = clean_item_level_dataset(raw)
clean.to_csv(PROCESSED/'olist_cleaned_item_level.csv',index=False)
cleaning_log.to_csv(REPORT/'cleaning_log.csv',index=False)
profile = pd.DataFrame([profile_dataset(clean)])
profile.to_csv(REPORT/'final_scale_proof.csv',index=False)
if not profile_dataset(clean)['meets_both_minimums']:
    raise ValueError('The cleaned dataset does not meet the assignment minimum of 15,000 rows and 10 columns. Review cleaning choices and source files; do not duplicate rows.')

# Five different Matplotlib visuals.
sales = category_sales(clean).head(10).sort_values()
plt.figure(figsize=(10,6)); sales.plot(kind='barh'); plt.title('Top 10 Product Categories by Sales Value'); plt.xlabel('Sales value (BRL)'); plt.ylabel('Product category'); plt.tight_layout(); plt.savefig(VISUALS/'01_sales_by_category.png',dpi=300); plt.close()
month = monthly_sales(clean)
plt.figure(figsize=(12,6)); month.plot(kind='line',marker='o'); plt.title('Monthly E-commerce Sales Value'); plt.xlabel('Month'); plt.ylabel('Sales value (BRL)'); plt.xticks(rotation=45,ha='right'); plt.tight_layout(); plt.savefig(VISUALS/'02_monthly_sales.png',dpi=300); plt.close()
delivery = clean['delivery_days'].dropna()
plt.figure(figsize=(10,6)); plt.hist(delivery,bins=30); plt.title('Distribution of Delivery Duration'); plt.xlabel('Delivery duration (days)'); plt.ylabel('Item records'); plt.tight_layout(); plt.savefig(VISUALS/'03_delivery_distribution.png',dpi=300); plt.close()
share = category_sales(clean).head(8)
plt.figure(figsize=(8,8)); plt.pie(share,labels=share.index,autopct='%1.1f%%',startangle=90); plt.title('Sales Value Share: Top 8 Categories'); plt.tight_layout(); plt.savefig(VISUALS/'04_category_sales_share.png',dpi=300); plt.close()
region = delivery_by_region(clean).head(10)['mean_delivery_days'].sort_values()
plt.figure(figsize=(10,6)); region.plot(kind='barh'); plt.title('Regions with Highest Average Delivery Duration'); plt.xlabel('Average delivery duration (days)'); plt.ylabel('Customer state'); plt.tight_layout(); plt.savefig(VISUALS/'05_delivery_by_region.png',dpi=300); plt.close()

# Result tables
category_sales(clean).head(10).to_csv(REPORT/'sales_by_category.csv')
clean.drop_duplicates('order_id')['order_status'].value_counts().to_csv(REPORT/'order_status_counts.csv')
delivery_by_region(clean).to_csv(REPORT/'delivery_by_region.csv')
monthly_sales(clean).to_csv(REPORT/'monthly_sales.csv')
clean.groupby('region')['order_value'].sum().sort_values(ascending=False).head(10).to_csv(REPORT/'sales_by_region.csv')
print('Pipeline complete. Check data/processed, report/ and visuals/.')
